# Local LLM on the 5090: llama.cpp router on :8080, models in models/abliterated/presets.ini.
set windows-shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]

model := "rvn-mtp"

# List recipes
default:
    @just --list

# Cheat sheet with examples
[script("pwsh", "-NoLogo", "-NoProfile")]
help:
    @'
    just                  # list recipes
    just help             # this cheat sheet
    just serve | stop | restart
    just status           # which model is loaded + VRAM
    just web              # open the chat UI at localhost:8080
    just chat orcarouter "your prompt"    # one-off prompt (default model: rvn-mtp)
    just warm heretic-ara # load a model ahead of time to skip the 10-17s swap
    just code orcarouter  # opencode on that model, in the folder you ran it from
    just smoke orcarouter 3   # one prompt (#3), quick sanity check
    just bench orcarouter     # speed + tool calls + full prompt set
    just bench-all            # full bench on all three models
    just pull <hf-repo> <file.gguf>       # download into models/abliterated
    just llama-latest     # newest llama.cpp build tag

    Models: rvn-mtp (~108 tok/s), orcarouter, heretic-ara, qwen3.8-stock, qwen4 (35B MoE),
            qwen4-heretic (abliterated qwen4)
    From another folder: just -f C:\Dev\local-llm\justfile code
    '@

# Start the router server (one model loaded at a time, swapped on demand)
serve:
    ./start-server.ps1
    @just _wait

# Stop the server
stop:
    Stop-Process -Name llama-server -ErrorAction SilentlyContinue; "stopped"

# Restart the server (e.g. after editing presets.ini)
restart: stop serve

# Health, model load state, VRAM
status:
    python tools/llm.py status
    nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader

# Open the web chat UI
web:
    Start-Process http://localhost:8080

# One-off prompt: just chat orcarouter "explain X"
chat m=model *prompt="Say hello in one sentence.":
    python tools/llm.py chat {{m}} {{quote(prompt)}}

# Load a model now so the first real request doesn't wait for the swap
warm m=model:
    python tools/llm.py chat {{m}} "Reply with: ok"

# Launch opencode on a local model (run from your project dir: just -f C:\Dev\local-llm\justfile code)
code m=model:
    Set-Location "{{invocation_directory()}}"; opencode --model llama-local/{{m}}

# Quick check: one prompt, no speed/tool tests (just smoke orcarouter 3)
smoke m=model n="1" max="8192":
    python bench/abliterated/bench.py smoke-{{m}} bench/abliterated/prompts/pentest.txt --model {{m}} --only {{n}} --skip-checks --max-tokens {{max}}

# Speed + tool-call checks + full prompt set on one model (just bench orcarouter)
bench m=model prompts="bench/abliterated/prompts/pentest.txt" max="8192":
    python bench/abliterated/bench.py {{m}} {{prompts}} --model {{m}} --max-tokens {{max}}

# Full bench on all three models, one after another
bench-all max="8192":
    foreach ($m in "rvn-mtp","orcarouter","heretic-ara") { python bench/abliterated/bench.py $m bench/abliterated/prompts/pentest.txt --model $m --max-tokens {{max}} }

# Download a GGUF into models/abliterated: just pull <hf-repo> <file>
pull repo file:
    python -m huggingface_hub.cli.hf download {{repo}} {{file}} --local-dir models/abliterated

# Show the newest llama.cpp build (we pin to bin/llamacpp-b13638)
llama-latest:
    python -c "import urllib.request,json; r=json.loads(urllib.request.urlopen('https://api.github.com/repos/ggml-org/llama.cpp/releases?per_page=1',timeout=30).read())[0]; print(r['tag_name'], r['published_at'])"

_wait:
    for ($i=0; $i -lt 30; $i++) { if ((python tools/llm.py status 2>$null) -and $LASTEXITCODE -eq 0) { python tools/llm.py status; exit 0 }; Start-Sleep 1 }; "server did not come up"; exit 1

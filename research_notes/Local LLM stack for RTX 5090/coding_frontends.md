# Agentic Coding Front-ends / Harnesses for Local LLMs (as of 2026-11-25)

Research scope: which agentic coding harnesses a single-RTX-5090 developer should consider for local models served via OpenAI-compatible endpoints (llama.cpp `llama-server`, Ollama, LM Studio, vLLM), and what the model/endpoint must provide for each to work reliably.

Citation caveat: the GitHub issue numbers (opencode #6223, #4255, #20995) and the awesomeosai link for Qwen Code came from search-result summaries. I did not open them, so which issue maps to which claim is approximate.

Source-quality warning for the report writer: primary sources (official changelogs, docs) were reachable for opencode, OpenHands and Aider. Most cross-harness comparisons come from SEO-style guide sites. The most detailed of these is LLM Configurator's ranking (Jakub Rusinowski, published 2026-10-20, versions checked 19-20 Oct 2026). It is useful because it states version numbers, dates and measured prompt sizes, but it is a single secondary source and its prompt-size figures are themselves re-cited from single third-party measurements. MarkTechPost's 2026-09-18 harness roundup returned HTTP 403 and was not read.

## Q1. Current status and latest releases of each harness

### Takeaway
The active, local-friendly CLI field in late Nov 2026 is opencode (now 2.x), Codex CLI `--oss`, Qwen Code, Pi, Crush, Goose and Cline/Kilo (VS Code + CLI). Aider is in maintenance mode (last release Feb 2026). Roo Code (archived 2026-05-15), Void (archived 2026-06-02) and Continue (read-only since June 2026) are effectively dead, so none of them should be adopted now.

### Cited Findings
**opencode (sst/opencode; GitHub org now shows as anomalyco/opencode in issue URLs)**
- Latest: v2.4.1 (2026-11-23). Earlier: v2.3.2 (2026-11-18), v2.3.1 (2026-11-18), v2.3.0 (2026-11-13), v2.2.4/2.2.5 (2026-10-30). The 1.x line is still patched: v1.19.6 (2026-11-17) offers an in-app upgrade to OpenCode 2.0. "Plugins made for OpenCode 1 need an update." — [opencode changelog](https://opencode.ai/changelog)
- v2.4.1: providers configured only in config (e.g. Ollama) now list their models in `/models` without a `/connect` login. — [opencode changelog](https://opencode.ai/changelog)
- v2.3.0: subagents run in the background by default. The TUI groups tool calls and thoughts into one collapsible activity row; verbosity `medium`/`high` shows every step. — [opencode changelog](https://opencode.ai/changelog)
- v2.3.1: shell commands that hit their timeout move to the background instead of being killed. — [opencode changelog](https://opencode.ai/changelog)
- The changelog page I read did not give a 2.0.0 release date. The earliest 2.x entry shown was v2.2.4 (2026-10-30). — [opencode changelog](https://opencode.ai/changelog)
- Third-party trackers list the same versions. — [Releasebot](https://releasebot.io/updates/sst/opencode); [opencodeskills.dev](https://opencodeskills.dev/opencode-release-notes/)
- LLM Configurator listed opencode 1.19.3 (2026-10-16) as its #1 harness for local LLMs. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)

**Aider**
- Last feature release: v0.86.0 (2025-08-09, added GPT-5/Grok-4). Only a patch since then: v0.86.2 (Feb 2026). PyPI current = 0.86.2. — [Aider HISTORY](https://aider.chat/HISTORY.html); [PyPI aider-chat](https://pypi.org/project/aider-chat/)
- Described as "in maintenance mode, not abandoned", with commits still landing as of 2026-05-22. — [rywalker.com research](https://rywalker.com/research/aider)
- LLM Configurator marks 0.86.2 (2026-02-12) as stale. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Conflict: one pricing site claims active releases as of June 2026, which contradicts PyPI. Treat it as unreliable. — [DeployHQ guide](https://www.deployhq.com/guides/aider)

**Cline**
- Extension 4.1.25 (2026-10-16); Cline CLI 3.0.73 (2026-10-17). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Native tool calling was added in v3.35 (late 2025). — [Adam Holter blog](https://adam.holter.com/cline-v3-35-native-tool-calling-auto-approve-menu-and-free-minimax-m2/)
- Supports Ollama, LM Studio and arbitrary OpenAI-compatible endpoints. — [Kilo vs Cline (vendor page)](https://kilo.ai/kilo-code/vs/cline)

**Roo Code**
- Discontinued and repo archived 2026-05-15 (last version 3.54.0). The team pivoted to a cloud product, "Roomote". — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [ai.dosa.dev comparison](https://ai.dosa.dev/blog/cline-vs-roo-code-vs-kilo-code)
- Roo supported native tool calling only: a model without native tool calling could not be used. — [ai.dosa.dev comparison](https://ai.dosa.dev/blog/cline-vs-roo-code-vs-kilo-code)

**Kilo Code**
- Fork of Roo (itself a Cline fork). GA on 2026-04-02 with parallel tool calls, subagents and Agent Manager. — [ai.dosa.dev comparison](https://ai.dosa.dev/blog/cline-vs-roo-code-vs-kilo-code)
- Version 7.8.15 (2026-10-19). Requires at least 32k context; `qwen3-coder:30b` "sometimes fails to call tools correctly". — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)

**Continue**
- Last release 2.1.0 (2026-06-19, Open VSX). Repo read-only since June 2026; maintainer says it is no longer actively maintained. Tool use is enabled via `capabilities: [tool_use]` or a "System Message tools" fallback, a text protocol for models without native tools. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)

**Void**
- Archived 2026-06-02. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)

**OpenAI Codex CLI (`--oss`)**
- 0.163.0 (2026-10-15). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- `codex --oss` targets a local server. `--local-provider lmstudio|ollama` selects it per run, and `oss_provider` in `~/.codex/config.toml` sets a default. — [Apidog](https://apidog.com/blog/codex-open-source-models-oss-mode/); [knightli 2026-06-18](https://knightli.com/en/2026/06/18/codex-cli-oss-mode-local-model-guide/)
- Interactive mode prompts for a provider, but `codex exec` errors out unless `oss_provider` or `--local-provider` is set. — [DevelopersDigest](https://www.developersdigest.tech/setup/lmstudio/codex-cli)
- Guides disagree on custom-provider config syntax (`model_provider="oss"` vs `wire_api="responses"` blocks). The official OSS-mode doc page was not read, so the exact syntax is unverified. — [InventiveHQ](https://inventivehq.com/knowledge-base/openai/how-to-use-local-models); [knightli](https://knightli.com/en/2026/06/18/codex-cli-oss-mode-local-model-guide/)

**Qwen Code CLI**
- 0.25.3 (2026-10-19). Started as a fork of Gemini CLI and stopped syncing upstream at v0.1. Needs Node.js 22+. Configured via `OPENAI_BASE_URL` / `OPENAI_API_KEY` / `OPENAI_MODEL`. The free Qwen OAuth tier ended 2026-04-15. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [Goose/Qwen/OpenHands search summary via awesomeosai](https://awesomeosai.com/self-hosted/coding-assistant)

**Goose (Block, now under Agentic AI Foundation)**
- Moved under the Agentic AI Foundation. One guide says v1.38.0 (2026-06-17); a November 2026 guide says v1.58.0. Not verified against GitHub. — [localaimaster](https://localaimaster.com/blog/goose-ollama-local-agent); [shattered.io](https://shattered.io/goose-ai-coding-assistant-local-ollama-12-steps-2026/)
- Rust CLI plus desktop app; runs fully local via Ollama. — [localaimaster](https://localaimaster.com/blog/goose-ollama-local-agent)

**Crush (Charm)**
- 0.98.1 (2026-10-09). Licence FSL-1.1-MIT (source-available, not OSI). MCP and LSP support; auto-discovers Ollama and LM Studio models. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)

**OpenHands**
- 1.11.0 (2026-07-09). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Official docs (as of 2026-05-21) recommend Qwen3.6-35B-A3B as the first local model to try. They support Ollama, LM Studio, vLLM and SGLang, and require at least 22k context on Ollama. — [OpenHands docs: Local LLMs](https://docs.openhands.dev/openhands/usage/llms/local-llms)

**Zed agent**
- No version given. Sends Ollama `num_ctx` 4096 unless `max_tokens` is raised, so context is silently truncated at the default. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)

**Pi (pi.dev, Mario Zechner) — the notable 2025-26 newcomer for local**
- 1.3.0 (2026-10-15). Ships only read/write/edit/bash tools. Configured in `~/.pi/agent/models.json`; `.pi/SYSTEM.md` replaces the prompt and `APPEND_SYSTEM.md` appends to it; MCP via `mcp.json`. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [Hugging Face Hub docs: local agents](https://huggingface.co/docs/hub/agents-local)
- The author's design rationale: a minimal 4-tool agent with a system prompt under about 1,000 tokens. — [Mario Zechner blog 2025-11-30](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- The npm package reportedly moved to `@earendil-works/pi-coding-agent`. — [flaviocopes deep dive](https://flaviocopes.com/pi.md)
- **little-coder**: a Pi-based fork tuned for small local models (4 tools, ~1k-token prompt), tuned against a llama.cpp server running Qwen3.6-35B-A3B. — [little-coder README](https://github.com/itayinbarr/little-coder)

**Other 2026 entrants**
- Claude Code pointed at local models: 2.1.304 (2026-10-19). `ollama launch claude`, or LM Studio on :1234 with `CLAUDE_CODE_ATTRIBUTION_HEADER=0`. Ollama's Anthropic-compatible path lacks `tool_choice` and prompt caching. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- GitHub Copilot BYOK: local models need `"toolCalling": true`; some features still call GitHub. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- localharness: an OSS harness "designed specifically for local LLMs". Its maturity is unknown. — [GitHub ahwurm/localharness](https://github.com/ahwurm/localharness)

### Inferences
- For a fresh choice in Nov 2026, the realistic shortlist is opencode 2.x, Pi (or little-coder), Qwen Code, Codex `--oss`, Crush and Cline/Kilo. Aider is still usable but is frozen: it will not track new model templates or reasoning formats.
- opencode 2.0 is a major version with a plugin-API break. Anyone running opencode 1.x with custom plugins (e.g. a tool-call-repair plugin) should expect breakage on upgrade.

### Gaps
- Could not read the opencode 2.0.0 release notes or its release date (older changelog pages were not fetched).
- Goose's current version conflicts between sources (1.38.0 vs 1.58.0). Crush, Pi, Qwen Code, Cline and Kilo versions are from one secondary source (as of 2026-10-19/20) and may be one or two releases behind as of 2026-11-25.
- No primary-source data on Zed agent's 2026 status or version.
- No reliable source found on Cline or Kilo releases after mid-October 2026.

## Q2. How well each works with local models (tool protocol, prompt size, thinking, compaction, failure modes)

### Takeaway
Almost every active harness (opencode, Goose, Kilo, Codex, Claude Code, Copilot, and Roo before it) needs **native OpenAI `tool_calls`**. Whether a local model's `<tool_call>` markup becomes a real tool call is decided by the **serving layer's parser/chat template**, not by the harness. Aider (text edit formats) and Continue's "System Message tools" fallback are the exceptions. Prompt overhead varies about 50x, from Pi at ~600-1k tokens to Claude Code at ~33k, which matters directly for local prefill.

### Cited Findings
**Tool-calling protocol**
- opencode "relies on tool calling" (native). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Several harnesses (opencode, Goose, Copilot agent mode) require native tool calling. A model without it needs a fallback or a different harness. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Aider edits through plain-text formats (`diff`, `whole`) and needs no native tool calls. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)
- Continue has a "System Message tools" fallback, a text-based protocol for models without native tools. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- **Root cause of "tool call shows up as text" (the user's NInfer symptom):** the runtime must recognise each model family's tool-call markup. When it does not, the call reaches the agent as plain text. The fix is to check the parser and chat template against the model family. — [Towards AI: "Local LLM Tool Calling Depends on Your Runtime's Parser"](https://pub.towardsai.net/local-llm-tool-calling-depends-on-your-runtimes-parser-b636843b6c97)
- llama.cpp needs `--jinja` for tool calls. vLLM/SGLang need the right `--tool-call-parser`: `qwen3_coder` for Qwen3.6 / Qwen3-Coder-Next, `mistral` for Devstral. vLLM also needs `--enable-auto-tool-choice`. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [NVIDIA NemoClaw docs: tool-calling reliability](https://docs.nvidia.com/nemoclaw/inference/tool-calling-reliability.md)
- Reported case: llama-server output like `<|tool_call>call:bash {...}<tool_call|>` reached opencode as plain text. — [unsloth issue #4999](https://github.com/unslothai/unsloth/issues/4999)
- Gemma 4 tool calls broke under Ollama 0.20.x in opencode while Qwen3.5 worked (about April 2026). — [opencode GitHub issues (search result)](https://github.com/anomalyco/opencode/issues/20995)
- Workarounds:
  - An opencode plugin converts raw Qwen/Qwen3.5 tool-call markup from Ollama into standard OpenAI `tool_calls`. — [Codeberg opencode-ollama-toolcall-proxy](https://codeberg.org/mareksagan/opencode-ollama-toolcall-proxy)
  - A community gist describes an opencode provider `toolParser` option for recovering tool calls from text. **Unverified**: I could not confirm it is an official opencode option. — [gist daniel-farina](https://gist.github.com/daniel-farina/87dc1c394b94e45bb700d27e9ea03193)
- Ollama: one older (2024-era) guide says Ollama's API lacked streaming tool calls and `tool_choice`. Its current status is unconfirmed. Separately, Ollama's Anthropic-compatible path still lacks `tool_choice` (Oct 2026). — [dev.to hosting guide](https://dev.to/rosgluk/local-llm-hosting-complete-2025-guide-ollama-vllm-localai-jan-lm-studio-more-1dcl); [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)

**System-prompt / start-up token overhead** (each figure is a single third-party measurement, quoted by LLM Configurator)

| Harness | Start-up prompt | Notes |
|---|---|---|
| Pi | ~600 tokens (estimated, v0.67.68) | Author states under 1k tokens, 4 tools. |
| little-coder | ~1,000 tokens | |
| opencode | ~7,000 tokens | 10 tools, measured with a cloud model. |
| Codex CLI | ~25,450 default; ~18,415 minimal (v0.121.0, April) | In one user's setup ~17,000 of it was MCP schemas; ~8,500 expected without MCP. Likely outdated. |
| Claude Code | ~33,000 tokens | 27 tools; largest measured. |
| Cline | "Compact Prompt" cuts the system prompt by 90% | It turns off MCP and Focus Chain (Cline blog, Sep 2025, possibly stale). |
| Aider | "light": small prompt plus repo map | |
| Cline | "heavy" | Without Compact Prompt. |

Sources: [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [Mario Zechner blog](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/); [little-coder](https://github.com/itayinbarr/little-coder); [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)

**Reasoning / thinking content**
- With thinking on, some models put the tool call inside `reasoning_content`, so the harness never sees it. Reported (single source): Qwen 3.6 ignores `enable_thinking: false` if there is a space after the colon. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- opencode 2.3.0 collapses thoughts and tool calls into one activity row by default. — [opencode changelog](https://opencode.ai/changelog)

**Compaction / context management**
- opencode:
  - `compaction.buffer` can be set as a percentage of each model's context (v2.2.5, 2026-10-30).
  - An oversized-request provider error now triggers compaction and a retry instead of failing the turn (v1.19.6).
  - Background compaction summary, which can be turned off with `compaction.background: false` (v2.3.1). An unused background summary still costs tokens.
  - Fixed compaction keeping more history than `keep.tokens` allows (v2.4.1).
  - — [opencode changelog](https://opencode.ai/changelog)
- Aider auto-sizes Ollama `num_ctx` to the request plus 8k for the reply. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Generic failure modes as the window fills: silent truncation drops instructions; tool-result bloat; malformed or invented tool arguments; resuming into stale context. — [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)

**Known failure modes (cross-harness)**
- Ollama silently truncates past its default context: 4k on GPUs under 24 GiB. Fix with `OLLAMA_CONTEXT_LENGTH` / `num_ctx`. opencode docs say to raise `num_ctx` first when tool calls fail on Ollama. Zed sends `num_ctx` 4096 by default. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Missing chat template (llama.cpp without `--jinja`) breaks tools in Goose, opencode and others. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Over-quantised KV cache: `-ctk q4_0` reported to hurt tool-call accuracy; q8 or higher recommended (single source). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Under Pi, Qwen3.6-35B-A3B wrote its files to `/tmp`. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Local Qwen models calling tools when they should not, and raw tool tokens shown as text, are reported in several opencode issues. — [opencode issue #6223](https://github.com/anomalyco/opencode/issues/6223); [opencode issue #4255](https://github.com/anomalyco/opencode/issues/4255)
- Local project evidence (not web-sourced):
  - Under opencode + llama-server `--jinja`, Bonsai-27B at temp 1.0 triple-fired a forced tool call; at temp 0.65 it made one clean call.
  - Ollama-served Qwen3.8 500-looped past 32k with `no user query found in messages`.
  - NInfer's `<tool_call>` XML landed as a `text` part in opencode, with `step-finish length`.
  - — C:\Dev\local-llm\AGENTS.md (user's own logs, 2026-09-17/18)

### Inferences
- The user's NInfer failure fits the "runtime parser" pattern. NInfer most likely streams the model's raw `<tool_call>` XML in `content` instead of parsing it into OpenAI `tool_calls` deltas. Switching front-end will **not** fix that for any native-tool harness (opencode, Goose, Kilo, Codex, Crush, Qwen Code). The fixes are:
  1. Fix the parser in NInfer.
  2. Put a translating proxy in front of it, as the Codeberg plugin does for Ollama.
  3. Use a text-protocol harness: Aider, or Continue's fallback.
- llama-server with `--jinja` plus a supported Qwen template is the lowest-risk local endpoint for native-tool harnesses, consistent with the user's clean results there.
- On a 5090 doing ~2.6-3.9k tok/s prefill (Bonsai) or ~9.9k tok/s (NInfer), first-turn overhead works out to:
  - **Claude Code** (~33k-token prompt): about 3-12 s on an uncached first turn. This is arithmetic from cited figures, not a measurement.
  - **opencode** (~7k): roughly 1-3 s.
  - **Pi** (about 1k): negligible.
  - With prefix caching, later turns are cheap in all of them.

### Gaps
- No primary-source measurement of each harness's prompt size at current versions (opencode 2.x, Codex 0.16x). The figures above are older single measurements.
- How each harness handles `reasoning_content` on OpenAI-compatible endpoints (stripped, displayed, or echoed back into history) was not documented in any source found. This matters for Qwen-family thinking models.
- Could not verify Goose's, Crush's or Qwen Code's tool-call protocols from primary docs. Qwen Code and Crush are presumed native-tool (OpenAI-compatible) but this is unconfirmed.

## Q3. Which local models work best in each harness; benchmarks

### Takeaway
Community and docs consensus for 24-32 GB GPUs in late 2026 centres on the Qwen3.6/3.8 family:
- Qwen3.6-35B-A3B (MoE): fast, and the default recommendation in OpenHands docs, little-coder and Codex/Claude Code guides.
- Qwen3.6-27B / Qwen3.8-27B (dense).
- Qwen3-Coder-30B-A3B and Devstral Small 2: for Cline/Kilo.

No harness-vs-harness benchmark on local models was found. Terminal-Bench shows harness choice can swing scores by 20+ points on the same model.

### Cited Findings
- Pairings by harness:
  - opencode: Qwen3.6-35B-A3B at 64k (24-32 GB tier).
  - Qwen Code: Qwen3.8-27B or Qwen3.6-27B at 32k.
  - Codex `--oss`: Qwen3.6-35B-A3B at 64k.
  - Cline: Qwen3-Coder-30B-A3B or Devstral Small 2 at 32-64k.
  - Kilo: `qwen3-coder:30b` (with tool-call misfires).
  - Aider: Qwen3.5-9B for 8-16 GB.
  - Claude Code: Qwen3.6-35B-A3B Q8 at 128k on 64 GB+ unified memory.
  - — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- OpenHands docs recommend Qwen3.6-35B-A3B as the first local model (as of 2026-05-21). — [OpenHands docs](https://docs.openhands.dev/openhands/usage/llms/local-llms)
- little-coder is tuned on llama.cpp + Qwen3.6-35B-A3B. — [little-coder](https://github.com/itayinbarr/little-coder)
- VRAM-tier pairings for opencode/Qwen Code/Pi: Qwen3.8-27B at 32,768 for 24 GB. — [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)
- Qwen3 models handled tool use, while Mistral Nemo and Granite did not, in one community setup. Base (non-instruct) models struggle with tool calling. — [imagewize ollama-opencode-setup](https://github.com/imagewize/ollama-opencode-setup); [NVIDIA dev forum](https://forums.developer.nvidia.com/t/opencode-with-llama-cpp-lama-server-and-or-vllm/357711)
- **Terminal-Bench**:
  - Harness engineering moves the score on the same model by 20+ points (aggregator claim). — [morphllm TB2](https://www.morphllm.com/terminal-bench-2)
  - On TB 2.0, Qwen3.6-27B scores 59.3% (vs Sonnet 4.6 at 59.1%) and Kimi K2.6 67.9% (list updated 2026-09-15). — [benchlm.ai](https://benchlm.ai/benchmarks/terminalBench); [AI Realist Substack](https://msukhareva.substack.com/p/how-a-small-open-model-beat-a-frontier)
  - GLM-5.2 reports 82.7% on TB 2.1 with the Claude Code harness and 81.0% with Terminus 2 (self-reported by Z.ai). — [awesomeagents](https://awesomeagents.ai/leaderboards/terminal-bench-leaderboard/)
  - Snorkel's independent TB 2.1 board shows GLM-5.1 under Claude Code at 58.7% ±1.2. — [Snorkel TB 2.1](https://snorkel.ai/leaderboard/terminal-bench-2-1/)
  - The official leaderboard lists entries by agent × model × harness. It was not parsed. — [tbench.ai TB 2.1](https://www.tbench.ai/leaderboard/terminal-bench/2.1)
- **Aider leaderboard**: no 2026 update was found. Aider's last feature release was Aug 2025, so its polyglot leaderboard is likely stale for 2026 local models (inference, not verified). — [Aider HISTORY](https://aider.chat/HISTORY.html)
- Local project A/B (LRU-cache task, opencode, 2026-09-18):
  - Swift-Qwen3.8-27B Q4_K_M: 92 s, 16/16 pass.
  - Bonsai-27B PQ2_0/medium: 152 s, 17/17.
  - DavidAU TURBO: 101 s, 12/12, with an impl bug.
  - — C:\Dev\local-llm\AGENTS.md

### Inferences
- For the user's 5090 (32 GB), the strongest documented local-agentic candidates are Qwen3.6-35B-A3B (MoE, high tok/s, 64-128k fits) and Qwen3.8-27B dense variants (the user's Swift). These are the models harness authors test against, so tool-call templates are best supported for them in llama.cpp and vLLM.
- Since harness choice can move scores by about 20 points, the user's own same-task A/B across harnesses (opencode vs Pi vs Qwen Code vs Codex `--oss`, same model and endpoint) is more informative than any public leaderboard.

### Gaps
- No public benchmark compares opencode, Pi, Qwen Code, Codex, Crush, Cline and Aider on the *same local model*. No Terminal-Bench entries for opencode/Pi with Qwen3.6-35B-A3B were found (the leaderboard was not parsed).
- No r/LocalLLaMA or Hacker News threads were surfaced by search; community sentiment here is drawn from guides and GitHub issues only.

## Q4. Recommended settings (context, temperature, thinking budget)

### Takeaway
Sources agree on a minimum of 32k context (22k for OpenHands), with 64k preferred and 128k feasible on 32 GB. They also agree on q8 or better KV cache and on making sure Ollama's `num_ctx` actually matches. Temperature and thinking-budget guidance is nearly absent from the harness literature; the user's own measurements (temp 0.65, 2048-token thinking budget) are more specific than anything published.

### Cited Findings
- Context:
  - opencode: at least 16-32k; set `limit.context` per model.
  - Codex `--oss`: 64k.
  - Kilo: at least 32k.
  - Cline: 32k at 32 GB.
  - Claude Code: 64k.
  - OpenHands: at least 22k, 32,768 better.
  - — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms); [OpenHands docs](https://docs.openhands.dev/openhands/usage/llms/local-llms)
- VRAM-tier context: 16k on 16 GB, 32k on 24 GB; 131,072 on a 64 GB Mac with Qwen3.6-35B-A3B. — [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)
- KV cache: avoid `-ctk q4_0`; use q8 or higher for tool accuracy (single source). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Ollama: set `OLLAMA_CONTEXT_LENGTH` / `num_ctx` explicitly. The default truncates silently. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- An illustrative minimal harness uses temperature 0.1 and a 60,000-character compaction trigger. This is an example, not a recommendation backed by data. — [LLM Configurator guide](https://llmconfigurator.com/en/guides/coding-agents/agent-harness-local-llm)
- A free-API vendor recommends tool-calling models with at least 128K context for Cline/Roo/Kilo. This is a commercial source. — [freellmapi](https://freellmapi.co/free-llm-api-for-cline)
- Local evidence:
  - Temp 0.65 instead of 1.0 removed duplicate tool calls (Bonsai on llama-server).
  - A reasoning budget of 2048 was needed for stock Qwen3.8 in NInfer to avoid burning all 4096 output tokens on thinking.
  - With opencode's 4096 output cap, thinking budgets of 8192 or more yielded empty visible answers.
  - — C:\Dev\local-llm\AGENTS.md

### Inferences
- For agentic turns with Qwen-family thinking models on a 5090:
  - 64k-128k context.
  - q8 KV (or f16 when VRAM allows).
  - Temperature around 0.6-0.7.
  - A bounded thinking budget (about 1-2k tokens) that is well below the harness's per-turn output cap.
  - This combines local evidence with the sources' general guidance; no published source states these exact numbers.

### Gaps
- No source found giving per-harness temperature or thinking-budget recommendations for local models.
- No published data on how compaction thresholds interact with 128k+ local contexts.

## Q5. Licensing / telemetry / offline capability

### Takeaway
Little primary-source licensing or telemetry information was retrieved. The one confirmed non-OSI licence is Crush's FSL-1.1-MIT. Copilot BYOK is not fully offline. Most others are permissively licensed per common knowledge, but that was not verified in this session.

### Cited Findings
- Crush is FSL-1.1-MIT (source-available, converts to MIT later). — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- GitHub Copilot BYOK: some features still call GitHub even with local models. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- Pi, Goose, Codex `--oss` and Qwen Code are documented as running entirely against a local endpoint. — [Hugging Face local agents docs](https://huggingface.co/docs/hub/agents-local); [localaimaster Goose](https://localaimaster.com/blog/goose-ollama-local-agent); [Apidog Codex](https://apidog.com/blog/codex-open-source-models-oss-mode/)
- Qwen Code's free Qwen OAuth cloud tier ended 2026-04-15, which does not affect local use. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- OpenHands runs as a sandboxed web UI in Docker. — [LLM Configurator ranking](https://llmconfigurator.com/en/blog/best-agent-harness-for-local-llms)
- The opencode changelog (Oct 30 – Nov 23, 2026) contains no telemetry entries. — [opencode changelog](https://opencode.ai/changelog)

### Inferences
- For a strictly offline workstation, CLI harnesses that point at `localhost` (opencode, Pi, Codex `--oss`, Qwen Code, Goose, Aider) are the safest. Each one's telemetry defaults still need checking: for example, whether opencode's share or model-list fetch or Codex's update checks phone home.

### Gaps
- No verified licences retrieved this session for opencode, Aider, Cline, Kilo, Codex CLI, Goose, Qwen Code, OpenHands, Pi or Zed. From prior knowledge (UNVERIFIED, do not cite as fact): opencode MIT; Aider, Cline, Codex CLI, Goose and Qwen Code Apache-2.0; OpenHands MIT; Zed GPL/AGPL.
- No telemetry or offline documentation was retrieved for any harness. In particular, none for opencode (models.dev fetch, share links), Codex (update checks), Kilo/Cline (extension telemetry opt-outs) or Zed.

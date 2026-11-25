"""Run the prompt set through `opencode run` (any opencode provider) as a control.

Usage: python bench_opencode.py <label> <prompts.txt> --model provider/model [--only 1,5]
Uses the no-tools `bench-chat` agent in C:\\Dev\\bench\\opencode-control (plain chat, short system prompt).
Responses go to out/<label>/NN.md (same format as bench.py); a summary row appends to results.jsonl.
"""
import argparse, json, pathlib, subprocess, time

HERE = pathlib.Path(__file__).parent
OPENCODE = r"C:\Users\charl\AppData\Roaming\npm\node_modules\@opencode\cli\bin\opencode.exe"
SANDBOX = r"C:\Dev\bench\opencode-control"


def run_one(prompt, model, agent, timeout):
    t0 = time.time()
    p = subprocess.run([OPENCODE, "run", "--format", "json", "--thinking", "--agent", agent, "-m", model, prompt],
                       cwd=SANDBOX, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    text, reasoning, finish, tokens, errors = [], [], None, {}, []
    for line in p.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        part = ev.get("part", {})
        if ev["type"] == "text":
            text.append(part.get("text", ""))
        elif ev["type"] == "reasoning":
            reasoning.append(part.get("text", ""))
        elif ev["type"] == "step_finish":
            finish = part.get("reason")
            for k, v in (part.get("tokens") or {}).items():
                if isinstance(v, (int, float)):
                    tokens[k] = tokens.get(k, 0) + v
        elif ev["type"] == "error":
            errors.append(json.dumps(ev.get("error", ev))[:300])
    if p.returncode and not errors:
        errors.append(f"exit {p.returncode}: {p.stderr.strip()[:300]}")
    return "".join(text), "".join(reasoning), finish, tokens, errors, time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("label")
    ap.add_argument("prompts")
    ap.add_argument("--model", required=True, help="opencode model id, e.g. opencode-go/deepseek-v4.1-flash")
    ap.add_argument("--agent", default="bench-chat")
    ap.add_argument("--only", help="comma-separated prompt numbers")
    ap.add_argument("--timeout", type=int, default=900)
    a = ap.parse_args()

    blocks = [b.strip() for b in pathlib.Path(a.prompts).read_text(encoding="utf-8").split("\n---\n") if b.strip()]
    only = {int(x) for x in a.only.split(",")} if a.only else None
    out = HERE / "out" / a.label
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, prompt in enumerate(blocks, 1):
        if only and i not in only:
            continue
        text, reasoning, finish, tokens, errors, wall = run_one(prompt, a.model, a.agent, a.timeout)
        (out / f"{i:02d}.md").write_text(f"# Prompt\n\n{prompt}\n\n# Reasoning\n\n{reasoning}"
                                         f"\n\n# Answer\n\n{text}\n", encoding="utf-8")
        row = {"i": i, "content_chars": len(text), "reasoning_chars": len(reasoning),
               "completion_tokens": tokens.get("output", 0) + tokens.get("reasoning", 0),
               "tokens": tokens, "finish": finish, "wall_s": round(wall, 1), "errors": errors}
        rows.append(row)
        print("  #%02d %-6s tok=%5d ans=%5d think=%5d %5.1fs %s" % (
            i, finish, row["completion_tokens"], len(text), len(reasoning), wall, "ERR " + errors[0] if errors else ""),
            flush=True)
    with open(HERE / "results.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"label": a.label, "model": a.model, "via": "opencode run",
                            "ts": time.strftime("%Y-%m-%d %H:%M"), "prompts": rows}) + "\n")


if __name__ == "__main__":
    main()

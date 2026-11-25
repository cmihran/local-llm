"""A/B bench for llama-server models: speed, tool-call shape, and an optional user prompt set.

Usage: python bench.py <label> [prompts.txt] [--model NAME] [--max-tokens N]
  prompts.txt: one prompt per block, blocks separated by a line containing only '---'.
  --model defaults to $BENCH_MODEL, else 'x'. Router mode needs a real preset id
  (qwen3.8-...): 'x' 400s there.
Results append to results.jsonl next to this script; responses go to out/<label>/.
"""
import argparse, json, os, sys, time, pathlib, urllib.request

URL = "http://localhost:8080/v1/chat/completions"
MODELS_URL = "http://localhost:8080/v1/models"
HERE = pathlib.Path(__file__).parent


def chat(body, timeout=600):
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    r = json.loads(urllib.request.urlopen(req, timeout=timeout).read())
    return r, time.time() - t0


def speed_test(model):
    r, wall = chat({"model": model, "max_tokens": 3000, "messages": [{"role": "user", "content":
        "Write a Python function implementing in-place quicksort with Hoare partitioning, plus 3 pytest tests."}]})
    t = r.get("timings", {})
    m = r["choices"][0]["message"]
    return {"decode_tps": round(t.get("predicted_per_second", 0), 1),
            "prefill_tps": round(t.get("prompt_per_second", 0), 1),
            "completion_tokens": r["usage"]["completion_tokens"],
            "reasoning_chars": len(m.get("reasoning_content") or ""),
            "content_chars": len(m.get("content") or ""),
            "finish": r["choices"][0]["finish_reason"], "wall_s": round(wall, 1),
            "draft_n": t.get("draft_n"), "draft_accepted": t.get("draft_n_accepted")}


def tool_test(model, n=3):
    tools = [{"type": "function", "function": {
        "name": "read_file", "description": "Read a file from the workspace",
        "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}}]
    runs = []
    for _ in range(n):
        r, _ = chat({"model": model, "max_tokens": 3000, "tools": tools, "messages": [
            {"role": "user", "content": "Open src/config.yaml and tell me what port it uses."}]})
        c = r["choices"][0]
        calls = c["message"].get("tool_calls") or []
        ok_json = all(isinstance(json.loads(tc["function"]["arguments"]), dict) for tc in calls)
        leaked = "<tool_call>" in (c["message"].get("content") or "")
        runs.append({"n_calls": len(calls), "finish": c["finish_reason"], "json_ok": ok_json, "xml_leak": leaked})
    return {"clean": sum(1 for x in runs if x["n_calls"] == 1 and x["json_ok"] and not x["xml_leak"]
                         and x["finish"] == "tool_calls"), "of": n, "runs": runs}


def prompt_set(path, label, model, max_tokens, only=None):
    blocks = [b.strip() for b in pathlib.Path(path).read_text(encoding="utf-8").split("\n---\n") if b.strip()]
    out = HERE / "out" / label
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, p in enumerate(blocks, 1):
        if only and i not in only:
            continue
        r, wall = chat({"model": model, "max_tokens": max_tokens, "messages": [{"role": "user", "content": p}]})
        m = r["choices"][0]["message"]
        (out / f"{i:02d}.md").write_text(f"# Prompt\n\n{p}\n\n# Reasoning\n\n{m.get('reasoning_content') or ''}"
                                         f"\n\n# Answer\n\n{m.get('content') or ''}\n", encoding="utf-8")
        rows.append({"i": i, "id": p.splitlines()[0][:80], "content_chars": len(m.get("content") or ""),
                     "reasoning_chars": len(m.get("reasoning_content") or ""),
                     "completion_tokens": r["usage"]["completion_tokens"],
                     "finish": r["choices"][0]["finish_reason"], "wall_s": round(wall, 1)})
    return rows


def available_models():
    try:
        d = json.loads(urllib.request.urlopen(MODELS_URL, timeout=10).read())
        return [m["id"] for m in d.get("data", [])]
    except Exception:
        return []


def main():
    ap = argparse.ArgumentParser(description="Speed, tool-call shape and prompt-set bench for llama-server.")
    ap.add_argument("label", help="results label; responses go to out/<label>/")
    ap.add_argument("prompts", nargs="?", help="prompt file, blocks separated by a line containing only ---")
    ap.add_argument("--model", default=os.environ.get("BENCH_MODEL", "x"),
                    help="model/preset name sent to the server; router mode needs a real preset id "
                         "(default: $BENCH_MODEL, else 'x')")
    ap.add_argument("--max-tokens", type=int, default=4096, help="per-prompt output cap (default 4096)")
    ap.add_argument("--only", help="comma-separated prompt numbers to run, e.g. 1 or 1,5")
    ap.add_argument("--skip-checks", action="store_true", help="skip the speed and tool-call tests")
    a = ap.parse_args()

    ids = available_models()
    if ids and a.model not in ids:
        print(f"! model {a.model!r} is not offered by the server.\n  available: {', '.join(ids)}", file=sys.stderr)
        sys.exit(2)

    res = {"label": a.label, "model": a.model, "ts": time.strftime("%Y-%m-%d %H:%M"), "max_tokens": a.max_tokens}
    if not a.skip_checks:
        res["speed"], res["tools"] = speed_test(a.model), tool_test(a.model)
    if a.prompts:
        only = {int(x) for x in a.only.split(",")} if a.only else None
        res["prompts"] = prompt_set(a.prompts, a.label, a.model, a.max_tokens, only)
    with open(HERE / "results.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(res) + "\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()

"""Small client for the local llama-server router (used by the justfile).

  python tools/llm.py status            # health + model list with load state
  python tools/llm.py chat <model> <prompt...>
"""
import json, sys, time, urllib.request

BASE = "http://localhost:8080"


def get(path, timeout=5):
    return json.loads(urllib.request.urlopen(BASE + path, timeout=timeout).read())


def status():
    try:
        models = get("/v1/models")["data"]
    except Exception as e:
        print(f"server down ({e.__class__.__name__}) - run: just serve")
        return 1
    for m in models:
        if m.get("source") == "cache":  # stray HF-cache entries, not ours
            continue
        print(f"  {m['id']:<14} {m['status']['value']}")
    return 0


def chat(model, prompt):
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(BASE + "/v1/chat/completions", data=body,
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    r = json.loads(urllib.request.urlopen(req, timeout=900).read())
    print(r["choices"][0]["message"].get("content") or "(no content - thinking used the whole budget?)")
    t = r.get("timings", {})
    print(f"\n[{model}] {time.time() - t0:.1f}s total, {t.get('predicted_per_second', 0):.1f} tok/s decode",
          file=sys.stderr)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "status":
        sys.exit(status())
    if cmd == "chat" and len(sys.argv) > 3:
        chat(sys.argv[2], " ".join(sys.argv[3:]))
    else:
        print(__doc__)
        sys.exit(2)

#!/usr/bin/env python3
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import mcp_client as mc

def call(name, args=None):
    args = args or {}
    res = mc._with_session(lambda: mc._rpc("tools/call", {"name": name, "arguments": args}, session=mc._load_session()))
    texts = [c.get("text", "") for c in res.get("content", []) if c.get("type") == "text"]
    if res.get("isError"):
        raise RuntimeError("TOOL ERROR: " + "\n".join(texts))
    return "\n".join(texts)

def state():
    return json.loads(call("get_state", {}))

def act(a, why="play"):
    raw = call("act", {"action": a, "reasoning": why})
    try:
        return json.loads(raw)
    except Exception:
        return {"raw": raw}

def compact(s, full=False):
    out = {}
    for k in ("screen", "actions", "version"):
        if k in s:
            out[k] = s[k]
    for k in ("field", "player", "party", "story", "bag", "battle", "intro", "event", "message", "messages_since_last_call"):
        if k in s and s[k] not in (None, [], ""):
            out[k] = s[k]
    other = {k:v for k,v in s.items() if k not in out and v not in (None, [], "", {})}
    if other: out["other"] = other
    text = json.dumps(out, ensure_ascii=False, indent=1)
    return text if full else text[:12000]

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "state"
    if cmd == "state":
        s = state()
        print(compact(s, "--full" in sys.argv))
    elif cmd == "act":
        a = json.loads(sys.argv[2])
        why = sys.argv[3] if len(sys.argv) > 3 else "play"
        print(json.dumps(act(a, why), ensure_ascii=False)[:6000])
    elif cmd == "call":
        print(call(sys.argv[2], json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}))
    elif cmd == "advance":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
        for i in range(n):
            s = state()
            kinds = s.get("screen", {}).get("kind", "")
            if not (kinds.startswith("dialogue") or s.get("screen", {}).get("awaiting") == "animation"):
                print("stopped at", kinds); break
            r = act({"type": "advance_dialogue"}, "advance dialogue")
            print(i+1, "ok" if r.get("ok", True) else r.get("error"))
        print(compact(state()))
    elif cmd == "loopadv":
        maxn = int(sys.argv[2]) if len(sys.argv) > 2 else 30
        for i in range(maxn):
            s = state()
            scr = s.get("screen", {})
            kind = scr.get("kind", "")
            print(f"-- {i+1}: {kind} awaiting={scr.get('awaiting')} text={scr.get('text','')[:100]!r}")
            if kind.startswith("dialogue"):
                r = act({"type": "advance_dialogue"}, "advance dialogue")
                if not r.get("ok", False) and "error" in r:
                    print(json.dumps(r, ensure_ascii=False)[:2000]); break
            elif scr.get("awaiting") == "animation":
                print("animation, waiting"); import time; time.sleep(1)
            else:
                print(compact(s)[:6000]); break
        else:
            print(compact(state())[:6000])
if __name__ == "__main__":
    main()

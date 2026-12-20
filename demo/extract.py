"""Turn a `claude -p --output-format stream-json` transcript into a small,
shareable replay script (demo/<name>.json) for demo/replay.py.

Keeps the user prompt, the assistant's visible text, each subagent launch
(description + model) and the final answer. Paths are made relative so no
local directory names leak into the repo.

    python3 demo/extract.py path/to/transcript.jsonl demo/resume.json --prompt "resume the mission"
"""
import argparse
import json
import re


def clean(text, roots):
    for r in roots:
        text = text.replace(r + "/", "").replace(r, ".")
    return re.sub(r"/Users/[^/\s]+/", "~/", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("out")
    ap.add_argument("--prompt", required=True)
    a = ap.parse_args()

    events, roots, total, seconds = [], set(), None, None
    for line in open(a.transcript):
        try:
            d = json.loads(line)
        except json.JSONDecodeError:
            continue
        if d.get("type") == "system" and d.get("cwd"):
            roots.add(d["cwd"])
        if d.get("type") == "result":
            u = d.get("usage") or {}
            seconds = round((d.get("duration_ms") or 0) / 1000)
            total = sum(u.get(k, 0) or 0 for k in (
                "input_tokens", "output_tokens",
                "cache_read_input_tokens", "cache_creation_input_tokens"))
        if d.get("type") != "assistant" or d.get("parent_tool_use_id"):
            continue  # skip subagents' own messages; show the elephant's view
        for b in d["message"].get("content", []):
            if b.get("type") == "text" and b["text"].strip():
                events.append({"kind": "text", "text": b["text"].strip()})
            elif b.get("type") == "tool_use":
                if b["name"] in ("Agent", "Task"):
                    i = b["input"]
                    events.append({"kind": "agent",
                                   "description": i.get("description", ""),
                                   "model": i.get("model") or "inherit"})
                elif b["name"] == "Skill":
                    events.append({"kind": "skill", "name": b["input"].get("skill", "")})
                else:
                    events.append({"kind": "tool", "name": b["name"]})

    roots = sorted(roots, key=len, reverse=True)
    for e in events:
        if "text" in e:
            e["text"] = clean(e["text"], roots)
    json.dump({"prompt": a.prompt, "events": events,
               "total_tokens": total, "seconds": seconds},
              open(a.out, "w"), indent=1, ensure_ascii=False)
    print(f"{len(events)} events -> {a.out}")


if __name__ == "__main__":
    main()

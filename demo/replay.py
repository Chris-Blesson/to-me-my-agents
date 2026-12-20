"""Replay a recorded mission in the terminal, sped up, for the README GIF.

Everything shown comes from a real run (see demo/extract.py); only the
timing is compressed.

    python3 demo/replay.py demo/resume.json
"""
import json
import sys
import time

DIM, BOLD, CYAN, GREEN, YELLOW, RESET = (
    "\033[2m", "\033[1m", "\033[36m", "\033[32m", "\033[33m", "\033[0m")
TIER = {"haiku": "🪶 light", "sonnet": "⚙️  standard", "inherit": "🧠 heavy"}
MAX_TEXT_LINES = 26


def type_out(text, delay=0.03):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def show(text, pause=0.05):
    lines = text.splitlines()
    if "🧾" in text and len(lines) > MAX_TEXT_LINES:
        start = next(i for i, l in enumerate(lines) if "🧾" in l)
        if start and lines[start - 1].startswith("```"):
            start -= 1
        head = lines[:12]
        tail = [l for l in lines[start:] if not l.startswith("```")]
        lines = head + [f"{DIM}  … (full answer in decision.md){RESET}", ""] + tail
    if len(lines) > MAX_TEXT_LINES:
        lines = lines[:MAX_TEXT_LINES] + [f"{DIM}  … ({len(text.splitlines()) - MAX_TEXT_LINES} more lines){RESET}"]
    for line in lines:
        line = line.replace("**", "")
        if line.startswith("#"):
            line = BOLD + line.lstrip("# ") + RESET
        print(line)
        time.sleep(pause)


def main():
    run = json.load(open(sys.argv[1]))
    print(f"{DIM}Real run, replayed faster. Recorded with Claude Code.{RESET}\n")
    sys.stdout.write(f"{BOLD}> {RESET}")
    type_out(run["prompt"])
    print()
    time.sleep(0.6)
    tools = 0
    for e in run["events"]:
        if e["kind"] == "skill":
            print(f"{CYAN}⏺ Skill: {e['name'].split(':')[-1]}{RESET}")
            time.sleep(0.5)
        elif e["kind"] == "tool":
            tools += 1
            if tools <= 4:
                print(f"{DIM}⏺ {e['name']}{RESET}")
                time.sleep(0.15)
        elif e["kind"] == "agent":
            tier = TIER.get(e["model"], e["model"])
            print(f"{GREEN}🐟 goldfish launched:{RESET} {e['description']}  {DIM}[{tier}]{RESET}")
            time.sleep(0.6)
        elif e["kind"] == "text":
            print()
            show(e["text"])
            print()
            time.sleep(0.8)
    if run.get("seconds"):
        print(f"{YELLOW}Real run time: {run['seconds']} s{RESET}")
    time.sleep(3)


if __name__ == "__main__":
    main()

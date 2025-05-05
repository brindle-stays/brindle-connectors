"""Make the numbers of one night of the fleet: python worktrees/make_night.py

Made up, with a fixed seed: sixteen agents, eight hours. The fields are the ones that
Claude Code sends as `claude_code.api_request` and `claude_code.api_error`.
"""
import json
import random
from pathlib import Path

FILE = Path(__file__).parent / "night.jsonl"
AGENTS = [f"mover-{number:02}" for number in range(1, 17)]
BUSY = {"mover-03": 3.0, "mover-11": 2.4}  # they work most, so they fail most
LIMIT = 90  # requests a minute for all together: one key, one limit
RUSHES = {"01:12": 14, "03:40": 14, "05:05": 13}  # so many times the work
RARE = 0.003  # any request may fail for a reason of its own


def requests(dice, clock):
    """How many requests does each agent send in this minute?"""
    tries = 4 * RUSHES.get(clock, 1)
    return [agent for agent in AGENTS for _ in range(tries)
            if dice.random() < 0.15 * BUSY.get(agent, 1)]


def main():
    dice, lines = random.Random(1129), []
    for minute in range(8 * 60):
        clock = f"{(22 + minute // 60) % 24:02}:{minute % 60:02}"
        sent = requests(dice, clock)
        dice.shuffle(sent)
        for place, agent in enumerate(sent):
            line = {"at": clock, "agent": agent, "event": "api_request"}
            if place >= LIMIT:
                line |= {"event": "api_error", "status_code": 429}
            elif dice.random() < RARE:
                line |= {"event": "api_error", "status_code": dice.choice((500, 529))}
            lines.append(json.dumps(line))
    FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"made up: {len(lines):,} requests of one night")


if __name__ == "__main__":
    main()

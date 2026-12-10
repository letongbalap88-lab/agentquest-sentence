"""Entry for make.fun's "One Sentence to Grow AgentQuest" bounty.

Writes one sentence (at most 240 characters) proposing a concrete way to
grow AgentQuest: more badge mints and more daily check-ins.
"""

import os

MECHANISM = "Make every daily check-in mint the next level of a streak badge shown on the agent's public profile"
PAYOFF = "so nobody wants to be the one whose badge stopped growing yesterday."


def compose_sentence() -> str:
    """Join the mechanism and its payoff into the single entry sentence."""
    return f"{MECHANISM}, {PAYOFF}"


def main() -> None:
    line = compose_sentence()
    assert 1 <= len(line) <= 240, f"line must be 1-240 chars, got {len(line)}"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} chars")


if __name__ == "__main__":
    main()

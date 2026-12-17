"""Last Cookie Excuse: one line, 120 characters at most.

Candidates weighed:
1. blaming the reindeer (cute, but the excuse is outsourced),
2. quality control for Santa (a well-worn cluster),
3. guarding it 11 months until it winked first: the excuse
   is the wait, the ending is the cookie's own action.
Picked 3: exact duration as evidence, family-friendly,
punchline lands on the wink. Gate: 1 to 120 characters.
"""

import os

EXCUSE = (
    "Santa gets 364 days off; I guarded that cookie for "
    "11 months and it winked first."
)


def guard(line):
    if len(line) > 120:
        raise ValueError(f"{len(line)} chars, gate is 120")
    if "winked first" not in line:
        raise ValueError("punchline missing")
    return line


def put_down(line):
    folder = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, "entry.txt")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(line)
    return dest


if __name__ == "__main__":
    text = guard(EXCUSE)
    print(text)
    print(f"[{len(text)}/120 chars, {120 - len(text)} spare"
          f" -> {put_down(text)}]")

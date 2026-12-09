"""Four Words, One Room — entry program.

Writes a single line (<=140 chars): one sentence of context, then the
direct-speech line actually said out loud in the room and instantly
regretted. No names, no company names, no identifying details.
"""
import os

ENTRY = 'Five interviewers stared as I blurted, "Wait \u2014 I meant the other company."'

def main() -> None:
    # Gate counts the file's characters: write exactly the line, no
    # trailing newline, so the file is 74 chars and nothing else.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

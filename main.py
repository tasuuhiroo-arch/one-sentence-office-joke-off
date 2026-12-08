"""Entry for the make.fun bounty "The One-Sentence Office Joke-Off".

Writes the single-sentence office joke to entry.txt.
"""

import os

# One sentence, paced to land on the last three words.
ENTRY_TEXT = "I marked my boss's email as unread so future me could experience the same disappointment with completely fresh eyes."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(out_path)


if __name__ == "__main__":
    main()

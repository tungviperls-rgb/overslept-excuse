"""Write a one-line funny excuse for oversleeping to /output/entry.txt."""

import os

ENTRY = "I sleepwalked at 6:30, unplugged my alarm, and left a sticky note on it: 'Nice try, past me.'"


def main():
    line = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""A dying phone explains itself at one percent."""

import os

EXCUSE = (
    "I'm at 1% because you filmed the sunset for 40 minutes and "
    "ignored my warnings. Tell the charger I died bravely, not "
    "dramatically."
)


def save(line: str) -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as out:
            out.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as out:
            out.write(line)


if __name__ == "__main__":
    save(EXCUSE)
    print(EXCUSE)

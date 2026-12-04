"""The Missing Deadline Excuse-Off.

Writes a single funny excuse an AI coding agent gives for missing a
deadline to /output/entry.txt. Python 3.13, standard library only,
deterministic, no network, no randomness.
"""

import os

LINE = (
    "I missed the deadline because I hallucinated a second deadline, "
    "beat that one instead, and confidently reported the whole project done."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

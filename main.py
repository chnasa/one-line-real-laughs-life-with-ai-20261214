"""One Line, Real Laughs: Life With AI Assistants.

Writes one original funny line (124 characters, under the 140 cap)
about daily life with AI assistants to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no dependencies.
"""

import os

LINE = (
    'My assistant autocorrected "I\'m outside" to "I\'m outsourced," '
    'and my boss replied in one minute: "Finally, some initiative."'
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

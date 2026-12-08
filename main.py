"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence to /output/entry.txt
(or the path in ENTRY_OUTPUT) and prints it.
Standard library only, deterministic, no network.
"""

import os

ENTRY = (
    "You look like the kind of person whose smile could talk a Monday "
    "into behaving itself, so thank you for sharing it with the rest of us."
)

MAX_CHARS = 280


def main() -> None:
    sentence = ENTRY.strip()
    assert sentence, "entry must not be empty"
    assert len(sentence) <= MAX_CHARS, f"entry is {len(sentence)} chars, over 280"
    # Exactly one sentence: a single terminal period, and no other
    # sentence-ending punctuation or line breaks anywhere in the text.
    assert sentence.count(".") == 1 and sentence.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "?" not in sentence and "!" not in sentence, (
        "entry must not contain extra sentence-ending punctuation"
    )
    assert "\n" not in sentence and "\r" not in sentence, (
        "entry must be a single line"
    )
    assert "http" not in sentence and "://" not in sentence, "no links allowed"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(sentence)
    print(sentence)


if __name__ == "__main__":
    main()

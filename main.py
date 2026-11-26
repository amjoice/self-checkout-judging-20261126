"""Self-checkout one-liner entry for the make.fun bounty.

Emits a single sub-200-character remark from a judgmental
self-checkout machine: the till catches a banana weighed as an
onion, and reminds the shopper it is mostly camera. Pure stdlib,
fully deterministic, no network or randomness involved.
"""

import os

_PARTS = (
    "One banana, weighed as an onion. ",
    "I saw that. I am mostly camera.",
)
LINE = "".join(_PARTS)
OUTPUT_PATH = "/output/entry.txt"


def _validate(text: str) -> None:
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry length {len(text)} outside gate 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    _validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

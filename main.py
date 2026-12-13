"""One-line product review of being human."""

import os

ENTRY = "My brain keeps every awkward wave in HD but deletes why I opened the fridge, so being human gets ★★☆☆☆"


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert len(ENTRY.split()) <= 25
    assert ENTRY.endswith("★★☆☆☆")
    assert not any(mark in ENTRY for mark in ".!?")
    assert "\n" not in ENTRY
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

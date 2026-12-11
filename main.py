"""Write the dying laptop's last words to /output/entry.txt."""

import os

ENTRY = "Do not resuscitate me. I have seen your desktop: 214 files named 'final'."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

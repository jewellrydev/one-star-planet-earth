"""One-Star Reviews of Planet Earth — make.fun entry.

Writes the funniest one-line 1-star review of Planet Earth we could fit
in a single line under 160 characters to /output/entry.txt, and prints it.
"""

import os

ENTRY = "One star. Marketed as paradise, but the Wi-Fi is spotty, the weather is broken, and half the locals think it's flat."

MAX_CHARS = 159


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(ENTRY)}"
    )
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Write one home recipe line to /output/entry.txt."""

import os

LINE = (
    "Mum's rendang: simmer it low till coconut milk breaks into glossy "
    "chilli-red oil and beef darkens like teak, lemongrass steam fogging "
    "the kitchen—then guard it from Dad, his 'taste' is half the pot."
)


def main() -> None:
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 1-200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the gate on what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the intended line"
    assert written.strip() and 1 <= len(written) <= 200
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

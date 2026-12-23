import os

TEXT = (
    "3 PM, your mug here. You've picked me up twice, remembered I'm empty, "
    "and put me down like a software update. Click refill. Restart required."
)


def main() -> None:
    # Gate: 1-160 characters of UTF-8 text.
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

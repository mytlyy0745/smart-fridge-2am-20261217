"""Write one smart-fridge family group-chat message to /output/entry.txt."""

import os

ENTRY = (
    "@Mom, 2:11 AM update: fourth opening, nothing taken — he's losing "
    "a staring contest to the cheesecake again, and my light just "
    "clocked in for its fourth shift."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"

    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

    print(ENTRY)
    print(f"{len(text)} chars (including trailing newline) -> {output_path}")


if __name__ == "__main__":
    main()

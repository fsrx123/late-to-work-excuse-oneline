"""Write the one-line late-to-work excuse entry."""

import os

ENTRY = (
    "I jump-started a stranger's car at 7:30, mine died doing it, "
    "and now we're both waiting for the tow truck I called for him."
)


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()

import os

ENTRY = "hi, it's your mug. 3pm and i'm bone dry, running on fumes and a ring stain. one refill and i won't judge that this is cup number four."


def main():
    # Guard the entry rules: exactly one line, at most 160 characters
    # including the trailing newline.
    assert "\n" not in ENTRY and len(ENTRY) + 1 <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

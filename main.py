# Entry polished after a first run.
# Entry polished after a first run.
"""One-line alarm clock snooze-button review entry."""

ENTRY = "Five stars: the snooze button ruins my dreams daily, and somehow I keep renewing that nine-minute subscription."

assert len(ENTRY) <= 140


import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

import os

ENTRY = (
    "BUG: App deleted my 47 drafts after I clicked 'Delete all 47 drafts?' "
    "and typed YES twice, please undo my confidence."
)


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""Entry for: My Houseplant Died, One Sentence: Its Funniest Excuse

Writes the one-sentence entry to /output/entry.txt (106 of at most 200
characters). Falls back to ./output/entry.txt only where /output cannot
be created (local runs).
"""

import os

# The plant's excuse is wounded pride, not thirst: the sitter faithfully
# watered the plastic ficus for the whole holiday, so dying became a
# matter of dignity — it refuses to be outlived by furniture.
# "Upholstery" lands last, demoting the rival plant to a sofa cushion.
ENTRY = (
    "Your plant sitter watered the plastic ficus for twelve days; "
    "I died rather than be outlived by upholstery."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

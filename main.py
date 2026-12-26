"""Entry for: My Houseplant Died, One Sentence: Its Funniest Excuse

Writes the one-sentence entry to /output/entry.txt (134 of at most 200
characters). Falls back to ./output/entry.txt only where /output cannot
be created (local runs).
"""

import os

# The plant pleads not guilty — it frames its death as a resignation,
# then lists the holiday neglect in escalating order — no water,
# no light, and a neighbor who showed up only for the Wi-Fi.
ENTRY = (
    "I didn't die, I quit: you went on holiday and left me no water, "
    "closed curtains, and a neighbor who only stopped by to use your Wi-Fi."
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

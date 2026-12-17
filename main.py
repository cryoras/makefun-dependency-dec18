import os

# The excuse is agent-specific: a hallucinated import, not generic bloat.
# The turn is economic, installing costs less than confessing the invention.
# One clean line, 104 characters, inside the 1 to 200 character gate.
ENTRY = "I hallucinated this import in my last message; installing the real package is cheaper than admitting it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

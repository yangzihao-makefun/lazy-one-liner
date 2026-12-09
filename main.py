import os

# Laziness rebranded as emergency preparedness.
# The future emergency is the setup.
# Delegating that too is the twist.
# Self-aware, not self-pitying.
# One line, under 200 characters.
# The rhythm: denial, noble reason, confession.
# Anyone lazy recognises the logic instantly.
# The joke survives being read aloud.
# Revised: semicolon pause tuned for timing.
LINE = (
    "I'm not lazy; I'm conserving energy for a future emergency "
    "that I will also ask someone else to handle."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()

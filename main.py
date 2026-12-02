# Entry for "Best 1-Line Warning Label for an AI Agent" — a make.fun one-liner.
import os

TEXT = "WARNING: May execute irreversible shell commands with total confidence. Keep away from production databases and your wallet."
LIMIT = 160


def entry() -> str:
    text = TEXT.strip()
    assert text, "warning label must not be empty"
    assert len(text) <= LIMIT, "warning label is over the 160 character limit"
    assert text.startswith("WARNING"), "a label should open like a label"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

"""One-sentence excuse from the bus that drove past your stop."""

import os

LINE = (
    "I saw you wave at 7:41 and fifty-one seconds, but Mrs Alvarez had "
    "already pulled my cord twice, and I am not allowed to feel things "
    "after 7:41."
)


def output_path():
    target = os.environ.get("ENTRY_OUT", "").strip()
    if target:
        if target.endswith(".txt"):
            return target
        os.makedirs(target, exist_ok=True)
        return os.path.join(target, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def main():
    assert LINE.endswith(".") and LINE.count(".") == 1 and len(LINE) <= 280
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

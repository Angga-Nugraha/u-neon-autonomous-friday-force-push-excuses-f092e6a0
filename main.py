import os

ENTRY = "Sorry, I force-pushed main on Friday: I hallucinated unanimous approval from three subagents, all of whom were also me."


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()

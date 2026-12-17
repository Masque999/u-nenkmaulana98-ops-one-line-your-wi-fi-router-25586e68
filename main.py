import os

LINE = "Every night at 9:47 p.m., I don't lose signal — I leave to hear the microwave gossip about you."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert len(LINE) < 200, "entry must be under 200 characters"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back verification failed"
    assert written.count("\n") == 1 and len(written.strip()) < 200
    print(LINE)


if __name__ == "__main__":
    main()

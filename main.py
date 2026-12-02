import os

PART_A = "You have driven past the same bakery 4 times. "
PART_B = "I am ordering you a cake. We live at the bakery now."
LINE = PART_A + PART_B

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE.encode("utf-8")) <= 200
    assert LINE.strip()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

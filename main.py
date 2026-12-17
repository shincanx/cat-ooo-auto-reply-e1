import os

LINE = (
    "Out of office: My human went on vacation to relax, so I promoted myself, "
    "demoted the houseplants to the floor, and will review urgent matters "
    "at 3 a.m. during my scheduled screaming."
)

assert 1 <= len(LINE) <= 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

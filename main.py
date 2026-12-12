import os

TEXT = (
    "By 2027 agents ship better everyday apps because they watch you hunt "
    "for the same button nightly and move it under your thumb.\n"
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

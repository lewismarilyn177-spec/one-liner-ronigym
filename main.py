import pathlib, os

LINE = "Skipping the gym so my muscles can rest from the heavy lifting they do every time I reach for my keys instead of my gym bag."

def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"entry.txt written: {len(LINE)} chars")

if __name__ == "__main__":
    main()

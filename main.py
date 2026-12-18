import os

LINE = (
    "Out of office: my human returns Monday; urgent matters may be slid "
    "under the door, where I will sit on them until they stop feeling urgent."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

import os

LINE = (
    "Sorry it's late — Tuesday was meetings about the deadline, Wednesday "
    "was recovering from those meetings, and Thursday was doing the actual "
    "work badly. It's done now, and it's better than the version you'd "
    "have gotten on time."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

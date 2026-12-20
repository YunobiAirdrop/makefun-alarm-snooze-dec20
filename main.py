import os

LINE = "Snooze #5, 6:47. I've screamed 45 unpaid minutes at your blanket since your 11:58 'one snooze only.' The coffee maker and I strike at 7."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

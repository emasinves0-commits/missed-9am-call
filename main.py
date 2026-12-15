import os

ENTRY = (
    "Sorry I missed the 9 AM call: at 8:52 the dentist numbed half my face, "
    "and I still can't say 'quarterly' without drooling."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

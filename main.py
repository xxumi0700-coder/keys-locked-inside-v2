import os

ENTRY = "We're right here on the hall table, watching you in your towel beg the locksmith at 7:03—next time, take us out before you take out the trash: grounded."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

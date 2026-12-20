import os

TEXT = (
    "i hid one of your shoes. not both, i'm not a monster. "
    "now neither of us can go anywhere alone. this is called teamwork."
)


def main():
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()

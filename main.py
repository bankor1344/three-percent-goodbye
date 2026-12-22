import os

TEXT = (
    "At 3%, tell my charger I loved it, tell your 47 tabs they killed me, "
    "and goodbye to that unsaved password."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()

import os

TEXT = (
    "My alarm snoozed me, my bus ghosted me, and my shoes are in couples "
    "therapy - honestly, arriving at all is the miracle."
)


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()

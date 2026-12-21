ENTRY_TEXT = "Call your mother. She's in the next room asking me if you've called. - Dad"


def main():
    print(ENTRY_TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()

def main():
    text = input("Input: ")

    for char in text:
        if char.lower() not in "aeiou":
            print(char, end="")
    print()


if __name__ == "__main__":
    main()

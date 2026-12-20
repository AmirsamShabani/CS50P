def main():
    plate = input("Plate: ")

    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # A plate must contain between 2 and 6 ASCII letters/numbers.
    if not 2 <= len(s) <= 6:
        return False

    if not s.isascii() or not s.isalnum():
        return False

    # The first two characters must be letters.
    if not s[:2].isalpha():
        return False

    number_started = False

    for char in s:
        if char.isdigit():
            # The first number cannot be zero.
            if not number_started and char == "0":
                return False
            number_started = True
        elif number_started:
            # No letters may appear after the numbers begin.
            return False

    return True


if __name__ == "__main__":
    main()

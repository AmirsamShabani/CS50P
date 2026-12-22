def main():
    x, y = get_int()
    percentage = round(x / y * 100)

    if percentage <= 1:
        print("E")
    elif percentage >= 99:
        print("F")
    else:
        print(f"{percentage}%")


def get_int():
    while True:
        Fraction = input("What's the fraction?").split("/")

        if len(Fraction) != 2:
            print("Fraction is not integer")
            continue

        try:
            Fraction[0] = int(Fraction[0])
            Fraction[1] = int(Fraction[1])

            if Fraction[1] == 0:
                print("Not valid")
                continue

            if Fraction[0] > Fraction[1]:
                print("Not valid")
                continue

            if Fraction[0] < 0 or Fraction[1] < 0:
                print("Not valid")
                continue

            break

        except ValueError:
            print("Fraction is not integer")

    return Fraction[0], Fraction[1]


main()
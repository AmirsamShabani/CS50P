def main():
    months = {
        "January": 1,
        "February": 2,
        "March": 3,
        "April": 4,
        "May": 5,
        "June": 6,
        "July": 7,
        "August": 8,
        "September": 9,
        "October": 10,
        "November": 11,
        "December": 12
    }

    while True:
        date = input("Date: ").strip()

        try:
            if "/" in date:
                month, day, year = date.split("/")

                month = int(month)
                day = int(day)
                year = int(year)

            else:
                parts = date.split()

                if len(parts) != 3 or not parts[1].endswith(","):
                    continue

                month_name = parts[0].title()
                day = int(parts[1][:-1])
                year = int(parts[2])

                month = months[month_name]

            if 1 <= month <= 12 and 1 <= day <= 31 and year > 0:
                break

        except (ValueError, KeyError):
            continue

    print(f"{year:04}-{month:02}-{day:02}")


main()

def main():
    num=input("Enter Life number(int/str):\n").strip().lower()
    match num:
        case 42:
            print("YES")
        case "42":
            print("YES")
        case "forty two":
            print("YES")
        case"forty_two":
            print("YES")
        case"forty-two":
            print("YES")
        case _:
            print("NO")
main()

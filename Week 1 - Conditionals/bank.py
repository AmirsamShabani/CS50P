def main():
    welcome=input("tell your greeting:").strip().lower()

    if (welcome.startswith("hello")):
      print("$0")
    elif (welcome.startswith("h")):
      print("$20")
    else:
      print("$100")

main()

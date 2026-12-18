def main():
    camel_case=input("Enter the camel_case phrase:\n")
    for i in camel_case:
        if i.isupper():
            print("_"+i.lower(),end="")
        else:
            print(i,end="")
main()

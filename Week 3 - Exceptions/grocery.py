def main():
    d = { }
    def get_order():
        while True:
            try:
                item = input().upper()
                if item in d:
                    d[item] += 1
                else:
                    d[item] = 1
            except EOFError:
                print()
                break
        for item in sorted(d):
            print(d[item], item)
    get_order()
main()

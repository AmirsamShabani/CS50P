def main():
    text=input("Enter your text:\n")
    def convert(text):
        text=text.replace(":)","🙂",)
        text=text.replace(":(","🙁")
        print(text)
    convert(text)
main()

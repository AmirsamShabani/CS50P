def main():
    name=input("Enter your file name with extension:\n").strip().lower()

    if not name.endswith((".txt",".gif",".jpg",".png",".pdf",".zip",".jpeg")):
        print("application/octet-stream")
        return

    elif  name.endswith(".txt"):
        print("text/plain")
    elif name.endswith(".gif"):
        print("image/gif")
    elif name.endswith(".jpg"):
        print("image/jpeg")
    elif name.endswith(".png"):
        print("image/png")
    elif name.endswith(".pdf"):
        print("application/pdf")
    elif name.endswith(".zip"):
        print("application/zip")
    else:
        print("image/jpeg")
main()

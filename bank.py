import string

def greeting():
    x = input("Greeting: ")
    y = x.lower().strip()
    if y[0] == "h" and y[0:5] != "hello":
        print("$20")
    elif y[0:5] == "hello":
        print("$0")
    else:
        print("$100")

greeting()

#create if else in function
def deep():
    x = input("What is the Answer to the Great Question of Life, the Universe and Everything? ")
    y = x.replace("-", " ").lower()
    if "42" in y:
        print("Yes")
    elif "forty-two" in y:
        print("Yes")
    elif "forty two" in y:
        print("Yes")
    else:
        print("No")

deep()

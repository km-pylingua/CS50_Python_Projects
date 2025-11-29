#user input & convert user input spaces to 3 dots
def playback():
    x = input("Enter your text: ")
    new_text = x.replace(" ", "...")
    print(new_text)

#execute program
playback()

import string

#convert strings to emojis
def convert(x):
   print(x.replace(":)", "🙂").replace(":(", "🙁"))

#create function for user
def main():
    y = input("Hello! Enter your text: ")
    return convert(y)

main()





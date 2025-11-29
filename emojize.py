import emoji

#create user input prompt for emoji code
input = input("Input: ")

#used function from emoji PIP import
emoji = emoji.emojize(input, language='alias')

#output retrieved emoji
print("Output:", emoji)

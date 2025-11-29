#create main function
def main():
    user_input = input("Input: ")
    output = remove_vowels(user_input)
    print("Output:", output)

#create a function that removes vowels and puts them in blank list
def remove_vowels(string):
    text = list(string)
    vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    for x in text:
        if x in vowels:
            text.remove(x)
    new_text = ''.join(text)
    return new_text

main()


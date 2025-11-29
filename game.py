#import random module
import random

while True:
    try:
        level = int(input("Level: "))
        if level > 0:
            random_number = random.randint(1, level)
            break
        else:
            continue

    except EOFError:
        break
    except ValueError:
        continue



while True:
    try:
        guess = int(input("Guess: "))
        if guess >0:
            if guess < random_number:
                print("Too small!")
                continue
            elif guess > random_number:
                print("Too large!")
                continue
            else:
                print("Just right!")
                break
        else: continue

    except EOFError:
        break
    except ValueError:
        continue

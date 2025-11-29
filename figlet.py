import sys
import random
from pyfiglet import Figlet

figlet = Figlet()

if len(sys.argv) == 1:
    available_fonts = figlet.getFonts()
    random_font = random.choice(available_fonts)
    figlet.setFont(font=random_font)

elif len(sys.argv) == 3:
    if (sys.argv[1] == "-f" or sys.argv[1] == "--font") and sys.argv[2] in figlet.getFonts():
        figlet.setFont(font=sys.argv[2])
    else:
        sys.exit("Try again")

else:
    sys.exit("Try again")

# outputs the desired text in font
input = input("Input: ")
print("Output:", figlet.renderText(input))

# if want random font then expects zero command line arguments
# if wants specific font, first of two should be --f or --font and second argument should be name of font, then expects 2 command line arguments
# exit the program using sys.exit() w/ error message if the first of the 2 arguments does not start with --f or --font or second argument is not name of font



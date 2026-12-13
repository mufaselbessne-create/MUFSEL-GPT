
import os

colors = {
    "1": ("\033[32m", "GREEN"),
    "2": ("\033[31m", "RED"),
    "3": ("\033[34m", "BLUE"),
    "4": ("\033[33m", "YELLOW"),
    "5": ("\033[36m", "CYAN"),
    "6": ("\033[35m", "PURPLE")
}

current_color = colors["1"][0]
reset = "\033[0m"

while True:
    os.system("clear")

    print(current_color + "================================")
    print("           MUFSEL GPT")
    print("================================")
    print("       COLOR CHANGER TOOL")
    print("================================")
    print("1. Green")
    print("2. Red")
    print("3. Blue")
    print("4. Yellow")
    print("5. Cyan")
    print("6. Purple")
    print("0. Exit")
    print("================================" + reset)

    choice = input("Select Color: ").strip()

    if choice == "0":
        print("Thank you for using MUFSEL GPT!")
        break

    elif choice in colors:
        current_color = colors[choice][0]
        color_name = colors[choice][1]

        print(current_color + color_name + " COLOR ACTIVATED!" + reset)
        input("Press Enter to continue...")

    else:
        print("Invalid Choice!")
        input("Press Enter to continue...")


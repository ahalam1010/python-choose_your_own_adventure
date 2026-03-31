user_name = input("Enter your name: ")

print(f"Welcome {user_name} to this adventure!")

choice = input("You are at a crossroads. Choose: left/right").lower()

if choice == "left":
    print("You see a river")
    choice2 = input("Choose: swim / build boat ").lower()

    if choice2 == "swim":
        print("You got eaten by a crocodile")
        print(f"Game Over! Goodbye {user_name}")
        quit()
    elif choice2 == "build":
        print("You safely cross")
        print(f"You win {user_name}")
        print("Thank You for playing")
    else:
        print("Invalid Input")
        quit()

elif choice == "right":
    choice1 = input("You enter a cave. Choose: explore / leave ").lower()
    if choice1 == "explore":
        print("You find treasure")
        print("You Win")
    elif choice1 == "leave":
        print("You got lost in the forest")
        print(f"Game Over! Goodbye {user_name}")
        quit()
    else:
        print("Invalid Input")
        quit()
else:
    print("Invalid Input")
    quit()

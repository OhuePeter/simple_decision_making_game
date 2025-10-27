name = input("What is your name?: ")
print("Hello", name, "Welcome to my game!")

should_we_play = input("Do you want to play? ").lower()

if should_we_play == 'yes':
    print("We are going to play.")
    direction = input("Do you want to go left or right? (left/right) ").lower()
    if direction == 'left':
        print("You missed the direction, You lose!")
    elif direction == 'right':
        choice = input("You have arrived at a bridge, Do you want to swim or cross it (swim/cross) ").lower()
        if choice == "swim":
            print("You got eaten by a shark, the game ends! ")
        elif choice == "cross":
            print("Congratulations! You won the game! ")
        else:
            print("invalid response, Game ends! ")            
    else:
        print("Invalid response, The Game ends! ")
elif should_we_play == "Maybe":
    print("I will see you tomorrow")
else:
    print("We are NOT playing...")


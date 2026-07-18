from betting import deposit
from game import spin


def main() -> None:
    print()
    print("Welcome to SLOTS!!!🎰🎰🎰")
    print()
    balance: int = deposit()
    while True:
        print(f"Current balance is: ${balance}")
        print()
        play: str = input("Press enter to play! (q to quit) ")
        if play == "q":
            break
        else:
            print()
            print("------------------------------")
            print()
        balance += spin(balance)
        if balance <= 0:
            print("You lost all your money!")
            break
    print()
    print(f"Thanks for playing!\nYou left with ${balance}.")


if __name__ == "__main__":
    main()

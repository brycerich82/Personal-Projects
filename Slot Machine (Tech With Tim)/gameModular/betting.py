from constants import MAX_BET, MAX_LINES, MIN_BET


def deposit() -> int:
    while True:
        ask_amount: str = input("How much would you like to deposit?: $")
        if ask_amount.isdigit():
            amount: int = int(ask_amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0...")
        else:
            print(f"{ask_amount} is not valid. Please enter numerical characters only.")
    return amount


def get_number_of_lines() -> int:
    while True:
        ask_lines: str = input(
            "How many lines would you like to bet on (1-" + str(MAX_LINES) + ")?: "
        )
        if ask_lines.isdigit():
            num_lines: int = int(ask_lines)
            if 1 <= num_lines <= MAX_LINES:
                break
            else:
                print(f"You must bet on 1-{MAX_LINES} lines.")
        else:
            print(f"{ask_lines} is not valid. Please enter numerical characters only.")
    return num_lines


def get_bet() -> int:
    while True:
        ask_amount_bet: str = input("How much would you like to bet on each line?: $")
        if ask_amount_bet.isdigit():
            amount: int = int(ask_amount_bet)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} and ${MAX_BET}")
        else:
            print(
                f"{ask_amount_bet} is not valid. Please enter numerical characters only."
            )
    return amount

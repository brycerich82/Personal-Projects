from betting import get_bet, get_number_of_lines
from constants import COLS, ROWS, symbol_count, symbol_value
from machine import check_winnings, get_slot_machine_spin, print_slot_machine


def spin(balance: int) -> int:
    number_of_lines: int = get_number_of_lines()
    while True:
        bets: int = get_bet()
        total_bet: int = bets * number_of_lines

        if total_bet > balance:
            print(
                f"You do not have enough to bet that amount, your current balance is ${balance}"
            )
            print()
        else:
            break

    print()
    print(
        f"You are betting: ${bets} on {number_of_lines} lines.\nTotal bet: ${total_bet}"
    )
    print()
    slots: list[list[str]] = get_slot_machine_spin(ROWS, COLS, symbol_count)
    print_slot_machine(slots)
    print()
    winnings: int
    winning_lines: list[int]
    winnings, winning_lines = check_winnings(slots, number_of_lines, bets, symbol_value)
    if winnings > 0:
        print(f"You won ${winnings}!!!🤑")
        print("You won on line(s):", *winning_lines)
        print()
    else:
        print("You are not a winner.😐\nTry again!")
        print()

    return winnings - total_bet

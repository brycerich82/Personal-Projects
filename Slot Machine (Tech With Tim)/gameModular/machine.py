import random


def check_winnings(
    columns: list[list[str]], lines: int, bets: int, values: dict[str, int]
) -> tuple[int, list[int]]:
    winnings: int = 0
    winning_lines: list[int] = []
    for line in range(lines):
        symbol: str = columns[0][line]
        for column in columns:
            symbol_to_check: str = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bets
            winning_lines.append(line + 1)

    return winnings, winning_lines


def get_slot_machine_spin(
    rows: int, cols: int, symbols: dict[str, int]
) -> list[list[str]]:
    all_symbols: list[str] = []
    for symbol, symbol_count in symbols.items():
        for _ in range(symbol_count):
            all_symbols.append(symbol)

    columns: list[list[str]] = []
    for _ in range(cols):
        column: list[str] = []
        current_symbols: list[str] = all_symbols[:]
        for _ in range(rows):
            value: str = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)
    return columns


def print_slot_machine(columns: list[list[str]]) -> None:
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()

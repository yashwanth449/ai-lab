
import random

def calculate_conflicts(board, col, row):
    conflicts = 0
    n = len(board)

    for c in range(n):
        if c != col:
            r = board[c]

            if r == row or abs(r - row) == abs(c - col):
                conflicts += 1

    return conflicts


def total_conflicts(board):
    n = len(board)
    total = 0

    for col in range(n):
        total += calculate_conflicts(
            board, col, board[col]
        )

    return total // 2


def print_board(board):
    n = len(board)

    for row in range(n):
        for col in range(n):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


def hill_climbing(n):
    board = [random.randint(0, n - 1) for _ in range(n)]

    print("\nInitial Board:")
    print_board(board)
    print("Initial Conflicts:", total_conflicts(board))

    max_steps = 10000

    for step in range(max_steps):

        conflicts = total_conflicts(board)

        if conflicts == 0:
            return board

        # Select a queen having conflicts
        conflicted = [
            col for col in range(n)
            if calculate_conflicts(
                board, col, board[col]
            ) > 0
        ]

        col = random.choice(conflicted)

        # Find minimum conflict position
        min_conflicts = float('inf')
        best_rows = []

        for row in range(n):
            value = calculate_conflicts(board, col, row)

            if value < min_conflicts:
                min_conflicts = value
                best_rows = [row]

            elif value == min_conflicts:
                best_rows.append(row)

        board[col] = random.choice(best_rows)

    return None


# Main program
n = int(input("Enter number of queens (N): "))

if n < 1:
    print("Enter a positive number!")
elif n == 2 or n == 3:
    print("No solution exists for N =", n)
else:
    solution = hill_climbing(n)

    if solution is not None:
        print("\nFinal Board:")
        print_board(solution)

        print("\nFinal Conflicts:",
              total_conflicts(solution))

        print("Solution Found!")
    else:
        print("\nSolution not found. Try again.")

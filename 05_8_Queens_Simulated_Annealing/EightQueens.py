import math
import random


def display(board):
    for queen_column in board:
        print(" ".join("Q" if queen_column == col else "." for col in range(len(board))))
    print()


def cost(board):
    count = 0

    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            same_column = board[i] == board[j]
            same_diagonal = abs(board[i] - board[j]) == j - i
            if same_column or same_diagonal:
                count += 1

    return count


def simulated_annealing(n):
    while True:
        board = [random.randrange(n) for _ in range(n)]
        print("Initial Board:")
        display(board)
        print("Initial Cost:", cost(board))

        temp = 100

        while temp > 0.1:
            old_cost = cost(board)

            if old_cost == 0:
                print("Final Board:")
                display(board)
                print("Final Cost:", old_cost)
                print("Solution Found!")
                return

            new_board = board.copy()
            row = random.randrange(n)
            new_board[row] = random.randrange(n)
            new_cost = cost(new_board)

            if new_cost < old_cost or random.random() < math.exp(
                (old_cost - new_cost) / temp
            ):
                board = new_board

            temp *= 0.99


if __name__ == "__main__":
    simulated_annealing(8)
# Program 4 : Hill Climbing search algorithm to solve N-Queens
# State  : state[c] = row of the queen placed in column c
# Cost   : h = number of pairs of queens attacking each other
# Goal   : h = 0
# Steepest ascent hill climbing is used. When a local minimum is
# reached the search is restarted from a new random state.

import random

N = 4
random.seed(1)


def display(state):
    for r in range(N):
        print('   ' + ' '.join('Q' if state[c] == r else '.'
                               for c in range(N)))
    print()


def cost(state):
    """Number of attacking pairs of queens."""
    attacks = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j]:                     # same row
                attacks += 1
            elif abs(state[i] - state[j]) == abs(i - j):  # same diagonal
                attacks += 1
    return attacks


def best_neighbour(state):
    """Return the neighbour with the lowest cost."""
    best = list(state)
    best_cost = cost(state)
    for c in range(N):
        for r in range(N):
            if r != state[c]:
                neighbour = list(state)
                neighbour[c] = r
                h = cost(neighbour)
                if h < best_cost:
                    best_cost = h
                    best = neighbour
    return best, best_cost


def hill_climbing():
    restarts = 0
    while True:
        current = [random.randrange(N) for _ in range(N)]
        print("Initial state (restart", restarts, ") cost =",
              cost(current))
        display(current)

        while True:
            current_cost = cost(current)
            if current_cost == 0:
                return current, restarts
            neighbour, neighbour_cost = best_neighbour(current)
            if neighbour_cost >= current_cost:
                print("Local minimum reached with cost =",
                      current_cost, ", restarting")
                print()
                break
            current = neighbour
            print("Moved to a better state, cost =", neighbour_cost)
            display(current)
        restarts += 1


print("Solving the", N, "- Queens problem using Hill Climbing")
print()
solution, restarts = hill_climbing()
print("Goal state reached with cost = 0 after", restarts, "restart(s)")
display(solution)
print("Queen positions (column : row) =",
      [(c, solution[c]) for c in range(N)])

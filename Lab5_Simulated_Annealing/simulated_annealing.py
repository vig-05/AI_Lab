# Program 5 : Simulated Annealing to solve the 8-Queens problem
# State  : state[c] = row of the queen placed in column c
# Cost   : number of pairs of queens attacking each other
# Goal   : cost = 0
#
# Algorithm (as given in the lab)
#   current <- initial state
#   T <- initial temperature
#   while T > minimum temperature
#        next  <- a random neighbour of current
#        dE    <- cost(next) - cost(current)
#        if dE < 0 then current <- next
#        else current <- next with probability p = e^(-dE/T)
#        T <- cooling_rate * T
#   return current

import random
import math

N = 8
random.seed(7)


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
            if state[i] == state[j]:
                attacks += 1
            elif abs(state[i] - state[j]) == abs(i - j):
                attacks += 1
    return attacks


def random_neighbour(state):
    """Move one randomly chosen queen to a new row in its column."""
    neighbour = list(state)
    col = random.randrange(N)
    row = random.randrange(N)
    while row == state[col]:
        row = random.randrange(N)
    neighbour[col] = row
    return neighbour


def simulated_annealing():
    current = [random.randrange(N) for _ in range(N)]
    print("Initial state, cost =", cost(current))
    display(current)

    T = 10.0                  # a large positive value
    cooling_rate = 0.999
    step = 0
    accepted_worse = 0

    while T > 0.0001:
        if cost(current) == 0:
            break
        nxt = random_neighbour(current)
        dE = cost(nxt) - cost(current)
        if dE < 0:                               # neighbour is better
            current = nxt
        else:                                    # may still accept it
            probability = math.exp(-dE / T)
            if random.random() < probability:
                current = nxt
                accepted_worse += 1
        T = T * cooling_rate                     # decrease T
        step += 1

    print("Iterations performed      =", step)
    print("Worse states accepted     =", accepted_worse)
    return current


solution = simulated_annealing()
print("Final state, cost =", cost(solution))
display(solution)

if cost(solution) == 0:
    print("Goal state reached : no two queens attack each other")
else:
    print("Search stopped before reaching a conflict free state")
print("Queen positions (column : row) =",
      [(c, solution[c]) for c in range(N)])

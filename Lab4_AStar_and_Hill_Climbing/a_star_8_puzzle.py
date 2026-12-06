# Program 3 : Implement A* search algorithm for the 8-Puzzle
# f(n) = g(n) + h(n)
#   g(n) : depth of the node
#   Case 1 : h(n) = number of misplaced tiles
#   Case 2 : h(n) = Manhattan distance

import heapq

START = (2, 8, 3,
         1, 6, 4,
         0, 7, 5)

GOAL = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)


def display(state):
    for r in range(3):
        row = state[3 * r: 3 * r + 3]
        print('   ' + ' '.join('_' if v == 0 else str(v) for v in row))
    print()


def successors(state):
    result = []
    blank = state.index(0)
    row, col = divmod(blank, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            target = r * 3 + c
            new = list(state)
            new[blank], new[target] = new[target], new[blank]
            result.append(tuple(new))
    return result


def misplaced_tiles(state):
    """h(n) = number of tiles that are not in their goal position."""
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != GOAL[i]:
            count += 1
    return count


def manhattan_distance(state):
    """h(n) = sum of the distances of every tile from its goal cell."""
    total = 0
    for i in range(9):
        tile = state[i]
        if tile != 0:
            j = GOAL.index(tile)
            total += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
    return total


def a_star(heuristic):
    """A* graph search. Returns the path from START to GOAL."""
    open_list = [(heuristic(START), 0, START, [START])]
    closed = set()
    expanded = 0

    while open_list:
        f, g, state, path = heapq.heappop(open_list)
        if state == GOAL:
            print("Nodes expanded =", expanded)
            return path
        if state in closed:
            continue
        closed.add(state)
        expanded += 1
        for child in successors(state):
            if child not in closed:
                h = heuristic(child)
                heapq.heappush(open_list,
                               (g + 1 + h, g + 1, child, path + [child]))
    return None


def solve(title, heuristic):
    print("=" * 52)
    print(title)
    print("=" * 52)
    print("h(start) =", heuristic(START))
    path = a_star(heuristic)
    print("Optimal solution in", len(path) - 1, "moves")
    print()
    for i, state in enumerate(path):
        print("Step", i, ":  g =", i, "  h =", heuristic(state),
              "  f =", i + heuristic(state))
        display(state)


print("Initial State :")
display(START)
print("Goal State :")
display(GOAL)

solve("Case 1 : h(n) = Number of misplaced tiles", misplaced_tiles)
solve("Case 2 : h(n) = Manhattan distance", manhattan_distance)

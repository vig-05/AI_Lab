# Program 2(b) : Implement Iterative Deepening Search (IDS)
# IDS repeatedly runs a depth limited search with the limit
# increased by one each time, so it finds the shallowest goal.

START = (2, 8, 3,
         1, 6, 4,
         0, 7, 5)

GOAL = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)

MAX_DEPTH = 20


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


def depth_limited_search(state, limit, path):
    """Depth limited DFS used by iterative deepening."""
    if state == GOAL:
        return path
    if limit == 0:
        return None
    for child in successors(state):
        if child not in path:                 # avoid cycles on the path
            result = depth_limited_search(child, limit - 1,
                                          path + [child])
            if result is not None:
                return result
    return None


def iterative_deepening_search():
    for limit in range(MAX_DEPTH + 1):
        print("Searching with depth limit =", limit)
        result = depth_limited_search(START, limit, [START])
        if result is not None:
            return result
    return None


print("Initial State :")
display(START)
print("Goal State :")
display(GOAL)

solution = iterative_deepening_search()

if solution is None:
    print("No solution found up to depth", MAX_DEPTH)
else:
    print()
    print("Goal reached using IDS in", len(solution) - 1, "moves")
    print()
    for i, state in enumerate(solution):
        print("Step", i, ":")
        display(state)

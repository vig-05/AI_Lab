# Program 2(a) : Solve the 8-Puzzle problem using Depth First Search
# The blank tile is represented by 0.
# DFS explores one branch as deep as the depth limit allows before
# backtracking to try the next branch.

START = (2, 8, 3,
         1, 6, 4,
         0, 7, 5)

GOAL = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)

DEPTH_LIMIT = 10


def display(state):
    for r in range(3):
        row = state[3 * r: 3 * r + 3]
        print('   ' + ' '.join('_' if v == 0 else str(v) for v in row))
    print()


def successors(state):
    """Return all states reachable by sliding one tile into the blank."""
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


def depth_first_search(state, limit, path, visited):
    """Recursive depth limited DFS. Returns the path to the goal."""
    if state == GOAL:
        return path
    if limit == 0:
        return None
    for child in successors(state):
        if child not in visited:
            visited.add(child)
            result = depth_first_search(child, limit - 1,
                                        path + [child], visited)
            if result is not None:
                return result
            visited.remove(child)
    return None


print("Initial State :")
display(START)
print("Goal State :")
display(GOAL)

solution = depth_first_search(START, DEPTH_LIMIT, [START], {START})

if solution is None:
    print("No solution found within depth limit", DEPTH_LIMIT)
else:
    print("Solution found using DFS in", len(solution) - 1, "moves")
    print()
    for i, state in enumerate(solution):
        print("Step", i, ":")
        display(state)

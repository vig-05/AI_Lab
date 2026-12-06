# Program 1(b) : Implement Vacuum Cleaner Agent
# Environment : two rooms A and B, each either Clean or Dirty.
# The agent is a simple reflex agent (condition-action rules) and
# is goal based : it stops when both the rooms are clean.


def reflex_action(location, status):
    """Condition-action rules of the simple reflex agent."""
    if status[location] == 'Dirty':
        return 'Suck'
    if location == 'A':
        return 'Move Right'
    return 'Move Left'


def goal_test(status):
    """Goal state : every room is clean."""
    return status['A'] == 'Clean' and status['B'] == 'Clean'


def vacuum_agent(location, status):
    cost = 0
    step = 0
    print("Initial state : A =", status['A'], ", B =", status['B'],
          ", Agent in room", location)

    while not goal_test(status):
        step += 1
        action = reflex_action(location, status)
        print("Step", step, ": Room", location, "is",
              status[location], "-> Action :", action)
        if action == 'Suck':
            status[location] = 'Clean'
        elif action == 'Move Right':
            location = 'B'
        else:
            location = 'A'
        cost += 1

    print("Goal state    : A =", status['A'], ", B =", status['B'])
    print("Total performance cost =", cost)


status = {'A': 'Dirty', 'B': 'Dirty'}
vacuum_agent('A', status)

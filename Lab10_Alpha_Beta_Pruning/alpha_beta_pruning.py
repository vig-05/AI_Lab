# Program 10 : Implement Alpha-Beta Pruning
#
# The game tree used is the one given in the lab :
#
#                        MAX (root)
#                  /                  \
#              MIN                      MIN
#            /     \                  /     \
#         MAX       MAX            MAX       MAX
#        /   \     /   \          /   \     /   \
#      10     9   14   18        5     4   50    3
#
# alpha : best value found so far for MAX
# beta  : best value found so far for MIN
# A branch is pruned when alpha >= beta.

INFINITY = float('inf')

TREE = [[[10, 9], [14, 18]],
        [[5, 4], [50, 3]]]

pruned = []


def alpha_beta(node, alpha, beta, maximizing, name, depth):
    pad = '  ' * depth

    if not isinstance(node, list):                   # leaf node
        print(pad + "Leaf " + name + " = " + str(node))
        return node

    if maximizing:
        print(pad + "MAX node " + name +
              "  (alpha=" + str(alpha) + ", beta=" + str(beta) + ")")
        value = -INFINITY
        for i, child in enumerate(node):
            child_name = name + "." + str(i + 1)
            value = max(value, alpha_beta(child, alpha, beta,
                                          False, child_name, depth + 1))
            alpha = max(alpha, value)
            if alpha >= beta:
                for j in range(i + 1, len(node)):
                    skipped = name + "." + str(j + 1)
                    pruned.append(skipped)
                    print(pad + "  PRUNED branch " + skipped +
                          "  (alpha=" + str(alpha) +
                          " >= beta=" + str(beta) + ")")
                break
        print(pad + "MAX node " + name + " value = " + str(value))
        return value

    print(pad + "MIN node " + name +
          "  (alpha=" + str(alpha) + ", beta=" + str(beta) + ")")
    value = INFINITY
    for i, child in enumerate(node):
        child_name = name + "." + str(i + 1)
        value = min(value, alpha_beta(child, alpha, beta,
                                      True, child_name, depth + 1))
        beta = min(beta, value)
        if alpha >= beta:
            for j in range(i + 1, len(node)):
                skipped = name + "." + str(j + 1)
                pruned.append(skipped)
                print(pad + "  PRUNED branch " + skipped +
                      "  (alpha=" + str(alpha) +
                      " >= beta=" + str(beta) + ")")
            break
    print(pad + "MIN node " + name + " value = " + str(value))
    return value


print("Alpha-Beta pruning on the given game tree")
print()
best = alpha_beta(TREE, -INFINITY, INFINITY, True, "Root", 0)
print()
print("Value of the root MAX node =", best)
print("Branches pruned :", ', '.join(pruned) if pruned else 'none')

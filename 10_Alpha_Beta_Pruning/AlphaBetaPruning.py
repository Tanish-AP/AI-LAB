from math import inf


GAME_TREE = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": ["L1", "L2"],
    "E": ["L3", "L4"],
    "F": ["L5", "L6"],
    "G": ["L7", "L8"],
    "L1": 10,
    "L2": 9,
    "L3": 14,
    "L4": 18,
    "L5": 5,
    "L6": 4,
    "L7": 50,
    "L8": 3,
}


def alpha_beta(node, alpha, beta, maximizing, depth=0):
    indent = "  " * depth
    children = GAME_TREE[node]

    if isinstance(children, int):
        print(f"{indent}Leaf {node} = {children}")
        return children

    role = "MAX" if maximizing else "MIN"
    print(f"{indent}{role} Node: {node}")
    value = -inf if maximizing else inf

    for index, child in enumerate(children):
        child_value = alpha_beta(child, alpha, beta, not maximizing, depth + 1)

        if maximizing:
            value = max(value, child_value)
            alpha = max(alpha, value)
        else:
            value = min(value, child_value)
            beta = min(beta, value)

        if alpha >= beta:
            skipped = children[index + 1:]
            if skipped:
                print(f"{indent}Pruned at {node}: {', '.join(skipped)}")
            break

    return value


if __name__ == "__main__":
    print("Starting Alpha-Beta Pruning...\n")
    best_value = alpha_beta("A", -inf, inf, True)
    print(f"\nBest achievable value at root (A): {best_value}")
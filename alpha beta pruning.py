

# Alpha-Beta Pruning with User Input

def alpha_beta(node, depth, alpha, beta, maximizing):

    # Base condition: Leaf node
    if depth == 0 or isinstance(node, int):
        return node

    if maximizing:

        max_eval = float('-inf')

        for child in node:

            eval_value = alpha_beta(
                child, depth - 1,
                alpha, beta, False
            )

            max_eval = max(max_eval, eval_value)
            alpha = max(alpha, eval_value)

            if beta <= alpha:
                print("Beta Pruning occurred!")
                break

        return max_eval

    else:

        min_eval = float('inf')

        for child in node:

            eval_value = alpha_beta(
                child, depth - 1,
                alpha, beta, True
            )

            min_eval = min(min_eval, eval_value)
            beta = min(beta, eval_value)

            if beta <= alpha:
                print("Alpha Pruning occurred!")
                break

        return min_eval


# Main Program

print("ALPHA-BETA PRUNING")
print("------------------")

n = int(input("Enter number of leaf nodes: "))

values = list(map(int, input(
    "Enter leaf node values: "
).split()))

if len(values) != n:
    print("Error: Enter exactly", n, "values.")

elif n == 0 or (n & (n - 1)) != 0:
    print("Error: Number of leaf nodes must be a power of 2.")

else:

    tree = values

    # Construct binary game tree

    while len(tree) > 1:

        new_level = []

        for i in range(0, len(tree), 2):

            new_level.append([tree[i], tree[i + 1]])

        tree = new_level

    # Calculate depth

    depth = 0
    temp = tree[0]

    while isinstance(temp, list):
        depth += 1
        temp = temp[0]

    print("\nGame tree constructed successfully!")

    # Apply Alpha-Beta Pruning

    result = alpha_beta(
        tree[0],
        depth,
        float('-inf'),
        float('inf'),
        True
    )

    print("\nOptimal value:", result)

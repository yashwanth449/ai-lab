def is_variable(x):
    return isinstance(x, str) and x.islower()


def unify(x, y, substitution):
    if substitution is None:
        return None

    if x == y:
        return substitution

    if is_variable(x):
        substitution[x] = y
        return substitution

    if is_variable(y):
        substitution[y] = x
        return substitution

    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            return None

        for a, b in zip(x[1:], y[1:]):
            substitution = unify(a, b, substitution)
            if substitution is None:
                return None

        return substitution

    return None


# Successful case
print("Successful Unification:")
x = ("P", "x", "John")
y = ("P", "Mary", "y")

result = unify(x, y, {})
if result is not None:
    print("Unification successful")
    print("Substitution:", result)
else:
    print("Unification failed")


# Unsuccessful case
print("\nUnsuccessful Unification:")
x = ("P", "x", "John")
y = ("Q", "Mary", "John")

result = unify(x, y, {})
if result is not None:
    print("Unification successful")
    print("Substitution:", result)
else:
    print("Unification failed")

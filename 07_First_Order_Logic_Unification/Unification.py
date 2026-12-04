def is_variable(term):
    return isinstance(term, str) and term[:1].isupper()


def occurs_check(variable, term, substitutions):
    if term == variable:
        return True
    if isinstance(term, list):
        return any(
            occurs_check(variable, argument, substitutions)
            for argument in term[1:]
        )
    if is_variable(term) and term in substitutions:
        return occurs_check(variable, substitutions[term], substitutions)
    return False


def unify_variable(variable, term, substitutions, depth):
    if variable in substitutions:
        return unify(substitutions[variable], term, substitutions, depth + 1)
    if is_variable(term) and term in substitutions:
        return unify(variable, substitutions[term], substitutions, depth + 1)
    if occurs_check(variable, term, substitutions):
        print("  " * depth + "Occurs check failed")
        return None

    substitutions[variable] = term
    return substitutions


def unify(left, right, substitutions=None, depth=0):
    if substitutions is None:
        substitutions = {}

    print("  " * depth + f"Unify({left}, {right})")

    if left == right:
        return substitutions
    if is_variable(left):
        return unify_variable(left, right, substitutions, depth)
    if is_variable(right):
        return unify_variable(right, left, substitutions, depth)

    if isinstance(left, list) and isinstance(right, list):
        if len(left) != len(right) or left[0] != right[0]:
            return None

        for first, second in zip(left[1:], right[1:]):
            substitutions = unify(first, second, substitutions, depth + 1)
            if substitutions is None:
                return None

        return substitutions

    return None


if __name__ == "__main__":
    expr1 = ["f", "X", ["g", "Y"]]
    expr2 = ["f", "b", ["g", "a"]]

    print("Starting Unification:\n")
    result = unify(expr1, expr2)
    print("\nFinal Unification Result:", result)
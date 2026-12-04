def format_clause(clause):
    if not clause:
        return "Empty Clause"

    return " OR ".join(
        f"{predicate}({', '.join(arguments)})"
        for predicate, *arguments in clause
    )


def resolve_unit(unit, clause, substitutions):
    grounded_clause = [
        (predicate, *(substitutions.get(arg, arg) for arg in arguments))
        for predicate, *arguments in clause
    ]

    predicate, *arguments = unit
    opposite = predicate[1:] if predicate.startswith("~") else "~" + predicate
    complementary_literal = (opposite, *arguments)

    grounded_clause.remove(complementary_literal)
    return grounded_clause


if __name__ == "__main__":
    kb = {
        "a": [("~food", "x"), ("likes", "John", "x")],
        "b1": [("food", "Apple")],
        "b2": [("food", "Vegetables")],
        "c": [("~eats", "x", "y"), ("killed", "x"), ("food", "y")],
        "d1": [("eats", "Anil", "Peanuts")],
        "d2": [("alive", "Anil")],
        "e": [("~eats", "Anil", "x"), ("eats", "Harry", "x")],
        "f": [("~alive", "x"), ("~killed", "x")],
        "g": [("killed", "x"), ("alive", "x")],
    }

    print("CNF Knowledge Base")
    for label, clause in kb.items():
        print(f"{label}. {format_clause(clause)}")

    kb["negated_goal"] = [("~likes", "John", "Peanuts")]
    print("\nGoal: likes(John, Peanuts)")
    print("Negated Goal:", format_clause(kb["negated_goal"]))

    proof_steps = [
        ("d2", "f", {"x": "Anil"}),
        ("d1", "c", {"x": "Anil", "y": "Peanuts"}),
        ("R1", "R2", {}),
        ("R3", "a", {"x": "Peanuts"}),
        ("R4", "negated_goal", {}),
    ]

    print("\nResolution Proof")
    for step, (unit_label, clause_label, substitutions) in enumerate(
        proof_steps, start=1
    ):
        unit_clause = kb[unit_label]
        clause = kb[clause_label]
        resolvent = resolve_unit(unit_clause[0], clause, substitutions)
        kb[f"R{step}"] = resolvent

        print(f"\nResolution {step}")
        print(" ", format_clause(unit_clause))
        print(" ", format_clause(clause))
        print("  Resolvent:", format_clause(resolvent))

        if not resolvent:
            print("\nContradiction found.")
            print("GOAL PROVED: John likes Peanuts.")
            break
def forward_chaining(initial_facts):
    facts = initial_facts.copy()
    round_number = 1

    while True:
        new_facts = set()

        for fact in facts:
            predicate = fact[0]

            if predicate == "Missile":
                missile = fact[1]
                new_facts.add(("Weapon", missile))

                if ("Owns", "A", missile) in facts:
                    new_facts.add(("Sells", "Robert", missile, "A"))

            elif predicate == "Enemy" and fact[2] == "America":
                new_facts.add(("Hostile", fact[1]))

            elif predicate == "Sells":
                _, seller, item, buyer = fact
                if (
                    ("American", seller) in facts
                    and ("Weapon", item) in facts
                    and ("Hostile", buyer) in facts
                ):
                    new_facts.add(("Criminal", seller))

        new_facts.difference_update(facts)
        if not new_facts:
            return facts

        print(f"\nRound {round_number} - New facts:")
        for predicate, *arguments in sorted(new_facts):
            print(f"  {predicate}({', '.join(arguments)})")

        facts.update(new_facts)
        round_number += 1


if __name__ == "__main__":
    initial_facts = {
        ("American", "Robert"),
        ("Enemy", "A", "America"),
        ("Owns", "A", "T1"),
        ("Missile", "T1"),
    }

    print("Query: Criminal(Robert)")
    inferred_facts = forward_chaining(initial_facts)

    if ("Criminal", "Robert") in inferred_facts:
        print("\nGoal Proved: Robert is Criminal")
    else:
        print("\nGoal Not Proved")
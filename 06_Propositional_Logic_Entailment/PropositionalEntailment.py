from itertools import product


def knowledge_base(a, b, c):
    return (a or c) and (b or not c)


def truth_symbol(value):
    return "T" if value else "F"


def tt_entails(query_name, query):
    entails = True

    print(f"\nQuery: {query_name}")
    print("A | B | C | KB | Query | KB => Query")
    print("-" * 36)

    for a, b, c in product((True, False), repeat=3):
        kb_value = knowledge_base(a, b, c)
        query_value = query(a, b, c)
        implication = not kb_value or query_value

        if not implication:
            entails = False

        print(
            f"{truth_symbol(a)} | {truth_symbol(b)} | {truth_symbol(c)} "
            f"| {truth_symbol(kb_value):^2} | {truth_symbol(query_value):^5} "
            f"| {truth_symbol(implication):^11}"
        )

    if entails:
        print("KB entails Query")
    else:
        print("KB does NOT entail Query")


if __name__ == "__main__":
    print("Knowledge Base: (A v C) ^ (B v ~C)")

    queries = [
        ("A", lambda a, b, c: a),
        ("C", lambda a, b, c: c),
        ("A -> B", lambda a, b, c: not a or b),
        ("B v C", lambda a, b, c: b or c),
    ]

    for query_name, query in queries:
        tt_entails(query_name, query)
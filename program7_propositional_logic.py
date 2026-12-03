from itertools import product

def implies(a, b):
    return (not a) or b


def query(model):
    return model['R']


def tt_entails(KB, query):

    symbols = ['P', 'Q', 'R']

    entailment = True

    print("\nTRUTH TABLE")
    print("-" * 75)

    print(
        f"{'P':^5}{'Q':^5}{'R':^5}"
        f"{'Q->P':^10}{'P->~Q':^10}"
        f"{'Q|R':^10}{'KB':^8}{'Query':^8}"
    )

    print("-" * 75)

    for values in product([False, True], repeat=3):

        model = dict(zip(symbols, values))

        P = model['P']
        Q = model['Q']
        R = model['R']

        c1 = implies(Q, P)
        c2 = implies(P, not Q)
        c3 = Q or R

        KB_value = c1 and c2 and c3

        query_value = query(model)

        print(
            f"{str(P):^5}{str(Q):^5}{str(R):^5}"
            f"{str(c1):^10}{str(c2):^10}"
            f"{str(c3):^10}{str(KB_value):^8}"
            f"{str(query_value):^8}"
        )

        if KB_value and not query_value:
            entailment = False

    print("-" * 75)

    if entailment:
        print("\nKB ENTAILS THE QUERY: TRUE")
    else:
        print("\nKB ENTAILS THE QUERY: FALSE")


# Knowledge Base:
# (Q -> P) AND (P -> NOT Q) AND (Q OR R)

# Query: R

tt_entails(None, query)
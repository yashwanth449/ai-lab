


from itertools import product

# Knowledge Base
# P -> Q
# P

def implies(p, q):
    return (not p) or q

# Check Knowledge Base
def check_kb(P, Q):
    return implies(P, Q) and P

# Check Entailment
def entails():
    symbols = ['P', 'Q']
    query = lambda P, Q: Q

    entailment = True

    print("P Q | KB | Query")
    print("----------------")

    for values in product([True, False], repeat=2):

        P, Q = values

        kb = check_kb(P, Q)
        result = query(P, Q)

        print(int(P), int(Q), "|", int(kb), "|", int(result))

        if kb and not result:
            entailment = False

    if entailment:
        print("\nKB entails the Query")
    else:
        print("\nKB does not entail the Query")


# Main Program
print("KNOWLEDGE BASE USING PROPOSITIONAL LOGIC")

entails()


# FIRST ORDER LOGIC RESOLUTION

# ---------------------------------
# 1. KNOWLEDGE BASE CREATION
# ---------------------------------

KB = []


def add_clause(clause):
    """Add a clause to the Knowledge Base."""
    if clause not in KB:
        KB.append(clause)


def create_KB():
    print("Enter clauses in CNF form.")
    print("Example: ~Human(x) | Mortal(x)")
    print("Enter 'done' when finished.\n")

    while True:
        clause = input("Enter clause: ").strip()

        if clause.lower() == "done":
            break

        literals = [x.strip() for x in clause.split("|")]
        add_clause(literals)

    print("\nKnowledge Base created successfully!")


# ---------------------------------
# 2. VARIABLE CHECKING
# ---------------------------------

def is_variable(term):
    return term.islower()


# ---------------------------------
# 3. PARSE PREDICATES
# ---------------------------------

def parse_literal(literal):

    literal = literal.strip()

    negated = literal.startswith("~")

    if negated:
        literal = literal[1:]

    name = literal[:literal.index("(")]
    args = literal[literal.index("(") + 1:-1]

    args = [x.strip() for x in args.split(",")]

    return negated, name, args


# ---------------------------------
# 4. UNIFICATION
# ---------------------------------

def substitute(term, theta):

    while term in theta:
        term = theta[term]

    return term


def unify_args(args1, args2):

    theta = {}

    for a, b in zip(args1, args2):

        a = substitute(a, theta)
        b = substitute(b, theta)

        if a == b:
            continue

        if is_variable(a):
            theta[a] = b

        elif is_variable(b):
            theta[b] = a

        else:
            return None

    return theta


# ---------------------------------
# 5. APPLY SUBSTITUTION
# ---------------------------------

def apply_substitution(clause, theta):

    result = []

    for literal in clause:

        neg, name, args = parse_literal(literal)

        new_args = [
            substitute(arg, theta)
            for arg in args
        ]

        sign = "~" if neg else ""

        new_literal = sign + name + "(" + ",".join(new_args) + ")"

        result.append(new_literal)

    return result


# ---------------------------------
# 6. RESOLUTION
# ---------------------------------

def resolve(c1, c2):

    resolvents = []

    for l1 in c1:

        for l2 in c2:

            neg1, name1, args1 = parse_literal(l1)
            neg2, name2, args2 = parse_literal(l2)

            # Check complementary predicates

            if name1 == name2 and neg1 != neg2:

                theta = unify_args(args1, args2)

                if theta is not None:

                    # Remove resolved literals

                    new_c1 = [x for x in c1 if x != l1]
                    new_c2 = [x for x in c2 if x != l2]

                    # Apply substitution

                    new_c1 = apply_substitution(new_c1, theta)
                    new_c2 = apply_substitution(new_c2, theta)

                    resolvent = list(set(new_c1 + new_c2))

                    resolvents.append(resolvent)

    return resolvents


# ---------------------------------
# 7. RESOLUTION ALGORITHM
# ---------------------------------

def resolution(KB, query):

    # Negate query and add to KB

    print("\nNegated Query:", query)

    clauses = KB.copy()
    clauses.append([query])

    print("\nStarting Resolution...\n")

    while True:

        new_clauses = []

        for i in range(len(clauses)):

            for j in range(i + 1, len(clauses)):

                resolvents = resolve(
                    clauses[i],
                    clauses[j]
                )

                for r in resolvents:

                    # Check empty clause

                    if len(r) == 0:

                        print("Empty clause obtained!")
                        print("Contradiction found.")

                        return True

                    # Avoid duplicate clauses

                    if r not in clauses and r not in new_clauses:

                        new_clauses.append(r)

        if not new_clauses:

            return False

        clauses.extend(new_clauses)

        print("New clauses generated:", new_clauses)


# ---------------------------------
# 8. MAIN PROGRAM
# ---------------------------------

def main():

    print("FIRST ORDER LOGIC USING RESOLUTION")
    print("----------------------------------")

    create_KB()

    print("\nEnter the NEGATED query.")
    print("Example: ~Mortal(Socrates)")

    query = input("Enter query: ").strip()

    result = resolution(KB, query)

    print("\n--------- RESULT ---------")

    if result:
        print("Query is TRUE (PROVED).")
    else:
        print("Query could not be proved.")


main()

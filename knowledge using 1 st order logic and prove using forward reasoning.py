# Forward Chaining in First Order Logic (simple version)

kb = []
facts = []

# Input facts
n = int(input("Enter number of facts: "))
for i in range(n):
    fact = input("Enter fact: ")
    facts.append(fact)

# Input rules
m = int(input("Enter number of rules: "))
for i in range(m):
    rule = input("Enter rule (premises -> conclusion): ")
    kb.append(rule)

# Input query
query = input("Enter query to prove: ")

# Forward chaining
def forward_chaining(facts, kb, query):
    inferred = list(facts)

    while True:
        new_fact = False

        for rule in kb:
            parts = rule.split("->")
            premises = parts[0].split("&")
            conclusion = parts[1].strip()

            premises = [p.strip() for p in premises]

            if all(p in inferred for p in premises):
                if conclusion not in inferred:
                    inferred.append(conclusion)
                    print("Derived:", conclusion)
                    new_fact = True

        if query in inferred:
            return True

        if not new_fact:
            return False


# Check query
if forward_chaining(facts, kb, query):
    print("Query is proved!")
else:
    print("Query cannot be proved.")

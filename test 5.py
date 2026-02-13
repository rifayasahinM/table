# Non-terminals
non_terminals = ["E", "E'", "T", "T'", "F"]

# Terminals
terminals = ["id", "+", "*", "(", ")", "$"]

# Create empty parsing table
table = {}

for nt in non_terminals:
    table[nt] = {}
    for t in terminals:
        table[nt][t] = ""

# Fill the table manually based on grammar

# E → T E'
table["E"]["id"] = "E → T E'"
table["E"]["("] = "E → T E'"

# E' → + T E'
table["E'"]["+"] = "E' → + T E'"

# E' → ε
table["E'"][")"] = "E' → ε"
table["E'"]["$"] = "E' → ε"

# T → F T'
table["T"]["id"] = "T → F T'"
table["T"]["("] = "T → F T'"

# T' → * F T'
table["T'"]["*"] = "T' → * F T'"

# T' → ε
table["T'"]["+"] = "T' → ε"
table["T'"][")"] = "T' → ε"
table["T'"]["$"] = "T' → ε"

# F → id
table["F"]["id"] = "F → id"

# F → ( E )
table["F"]["("] = "F → ( E )"

# Print the parsing table
print("\nPredictive Parsing Table:\n")

# Print header
print(f"{'':10}", end="")
for t in terminals:
    print(f"{t:15}", end="")
print()

# Print rows
for nt in non_terminals:
    print(f"{nt:10}", end="")
    for t in terminals:
        print(f"{table[nt][t]:15}", end="")
    print()

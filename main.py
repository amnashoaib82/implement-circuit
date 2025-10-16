def logic_circuit(A, B, C):
    AND1 = A and B
    AND3 = B and C
    OR1 = B or C
    AND2 = OR1 and AND3
    Q = AND1 or AND2
    return Q

# Test all combinations of A, B, C (0 and 1)
for A in [0, 1]:
    for B in [0, 1]:
        for C in [0, 1]:
            Q = logic_circuit(A, B, C)
            print(f"A={A}, B={B}, C={C} => Q={Q}")

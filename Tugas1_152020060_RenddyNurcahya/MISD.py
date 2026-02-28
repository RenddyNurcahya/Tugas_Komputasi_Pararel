# MISD: Multiple Instruction, Single Data

def algorithm_A(data):
    return data * 2

def algorithm_B(data):
    return data + 10

def algorithm_C(data):
    return data ** 2


data = 5  # single data

result_A = algorithm_A(data)
result_B = algorithm_B(data)
result_C = algorithm_C(data)

print("MISD Results:")
print("A:", result_A)
print("B:", result_B)
print("C:", result_C)
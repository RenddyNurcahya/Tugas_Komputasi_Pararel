# SISD: Single Instruction, Single Data

def sisd_program(data):
    # satu instruksi
    result = data * 2
    return result


data = 5
output = sisd_program(data)
print("SISD Output:", output)
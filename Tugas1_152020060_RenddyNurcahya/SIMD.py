# SIMD: Single Instruction, Multiple Data

def simd_program(data_list):
    # satu instruksi yang sama untuk banyak data
    result = [data * 2 for data in data_list]
    return result


data = [1, 2, 3, 4, 5]
output = simd_program(data)
print("SIMD Output:", output)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0][0])
print(matrix[1][2])

matrix[2][1] = 88
print(matrix)

for row in matrix:
    for col in row:
        print(col, end = " ")
    print(" ")



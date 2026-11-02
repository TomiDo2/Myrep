matrix_A = [[1, 2], [3, 4]]
matrix_B = [[5, 6], [7, 8]]



def matrix_mult(matrix_A, matrix_B):
    num_rowA = len(matrix_A[0])
    num_colA = len(matrix_A)
    num_rowB = len(matrix_B[0])
    num_colB = len(matrix_B)
    row_sum = []
    #col_sum = []    

    for row in range(num_rowA):
        #current_col_sum = 0
        for col in range(num_colA):
            for rowb in range(num_rowB):
                for colb in range(num_colB):
                    c = (matrix_A[row][col] * matrix_B[rowb][colb]) + (matrix_A[row][col+1] * matrix_B[rowb][colb])
                    row_sum.append(c)
        #col_sum.append(current_col_sum)
    return row_sum
#, col_sum

print(matrix_mult(matrix_A, matrix_B))
# mat = matrix_A[0][1]
# print(mat)
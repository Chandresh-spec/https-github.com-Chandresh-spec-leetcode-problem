class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])

        cols = 1

        # Step 1: Mark rows and columns
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    if j == 0:
                        cols = 0
                    else:
                        matrix[0][j] = 0
                    matrix[i][0] = 0

        # Step 2: Set zeroes except first row and first column
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Step 3: Handle first row
        if matrix[0][0] == 0:
            for j in range(n):
                matrix[0][j] = 0

        # Step 4: Handle first column
        if cols == 0:
            for i in range(m):
                matrix[i][0] = 0
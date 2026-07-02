class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        n=len(matrix[0])
        m=len(matrix)
        arr=[[0 for _ in range(n)]for _ in range(n)]
        for i in range(m):
            for j in range(n):
                arr[j][n-i-1]=matrix[i][j]
        

        
        for i in range(m):
            for j in range(m):
                matrix[i][j]=arr[i][j]

        return matrix
        
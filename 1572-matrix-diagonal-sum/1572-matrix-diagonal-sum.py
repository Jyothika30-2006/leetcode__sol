class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n=len(mat)
        total=0
        for i in range(len(mat)):
            for j in range(len(mat[i])):
                if i==j or i+j==n-1:
                    total+=mat[i][j]
        return total
        
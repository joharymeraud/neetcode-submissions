class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        num = [[0 for j in range(n)] for i in range(m)]

        for i in range(m-1,-1,-1):
            num[i][n-1]=1 
        for j in range(n-1,-1,-1):
            num[m-1][j] =1

        for i in range(m-2,-1,-1):
            for j in range(n-2,-1,-1):
                num[i][j]=num[i+1][j]+num[i][j+1]

        return num[0][0]
        
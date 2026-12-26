class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n2=len(text2)
        n1=len(text1)

        T = [[0 for j in range(n2+1)] for i in range(n1+1)]

        for i in range(1,n1+1):
            for j in range(1,n2+1):
                if text1[i-1]==text2[j-1]:
                    T[i][j]=T[i-1][j-1]+1
                else:
                    T[i][j]=max(T[i][j-1],T[i-1][j])
        return T[n1][n2]

        
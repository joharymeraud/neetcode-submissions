class Solution:
    def countSubstrings(self, s: str) -> int:
        tot=0
        n=len(s)
        #pour trouver les palinromes paires:
        for c in range(n):
            r=1
            while c+r <=n-1 and c-r >=0 and s[c-r]==s[c+r]:
                tot+=1
                r+=1
        #pour trouver les palindromes impaires
        for c in range(1,n):
            centre1=c-1
            centre2=c
            r=0
            while centre1-r>=0 and centre2+r<=n-1 and s[centre1-r]==s[centre2+r]:
                tot+=1
                r+=1
            
        return tot+n



        

        
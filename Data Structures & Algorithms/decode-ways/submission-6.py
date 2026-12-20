class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        d=set()

        for i in range(1,27):
            d.add(str(i))

        l=[0 for i in range(n)]

        l[0] = 1 if s[0] != '0' else 0
        if n == 1:
            return l[0]
        l[1] = (l[0] if s[1] != '0' else 0) + (1 if s[0:2] in d else 0)


        for i in range(2,n):
            nv=0
            if s[i-1:i+1] in d:
                nv+=l[i-2]
            if s[i] !='0':
                nv+=l[i-1]
            l[i]=nv
        return l[n-1]
        
        
        

        
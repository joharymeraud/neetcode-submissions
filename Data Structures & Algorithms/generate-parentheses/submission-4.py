class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def bt(path,s):
            if 2*n-len(path)<s:
                return 
            if len(path)==2*n:
                if s==0:
                    res.append("".join(path))
            else:
                if s>=1:
                    bt(path+['('],s+1)
                    bt(path+[')'],s-1)
                elif s==0:
                    bt(path+['('],s+1)
        bt([],0)
        return res



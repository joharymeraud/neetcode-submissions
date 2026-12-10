class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        res=[]
        def bt(path,l):
            if len(l)==0:
                res.append(path)
            else:
                bt(path+[l[0]],l[1:])

                for i in range(len(l)):
                    if l[i] !=l[0]:
                        break
                    elif i ==len(l)-1:
                        i=len(l)
                bt(path,l[i:])
                
                    
        bt([],nums)
        return res
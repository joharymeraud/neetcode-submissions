class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        def bt(path,l):
            if len(path)==len(nums):
                res.append(path)
            else:
                for i in range(len(l)):
                    bt(path+[l[i]],l[:i]+l[i+1:])
        bt([],nums)
        return res

        
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n=len(nums)
        res=[]
        def bt(path,nums):
            if len(nums)==0:
                res.append(path)
            else:
                chose=path
                bt(path+[nums[0]],nums[1:])
                bt(path,nums[1:])

        bt([],nums)
        return res
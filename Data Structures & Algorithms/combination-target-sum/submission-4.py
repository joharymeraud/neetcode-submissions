class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[]
        def bt(path,summ):
            if summ>target:
                return
            elif summ==target:
                res.append(path)
            else:
                for num in nums:
                    if (not path) or (path and path[-1]<=num):
                        bt(path+[num],summ+num)

        bt([],0)
        return res





        
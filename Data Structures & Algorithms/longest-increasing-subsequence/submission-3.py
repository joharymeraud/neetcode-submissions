class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n=len(nums)
        best = [1 for i in range(n)]

        for i in range(n):
            maxi=1
            for j in range(i):
                if nums[j]<nums[i]:
                    if best[j]+1>maxi:maxi=best[j]+1
            best[i]=maxi

        return max(best)


        

        
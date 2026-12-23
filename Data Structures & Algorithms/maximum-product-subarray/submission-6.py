class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=len(nums)
        best = [1 for i in range(n)]
        worst=[1 for i in range(n)]

        worst[0]=nums[0]
        best[0]=nums[0]
        for i in range(1,n):
            best[i] = max(nums[i],best[i-1]*nums[i],worst[i-1]*nums[i])
            worst[i]= min(nums[i],best[i-1]*nums[i],worst[i-1]*nums[i])
        return max(best)

                       



        
class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if n==0:
            return 0 
        l = [0 for i in range(n)]
        if n==1:
            return nums[0]
        if n==2:
            return max(nums[1],nums[0])
        else:
            l[0]=nums[0]
            l[1]=max(nums[1],nums[0])
        for i in range(2,n):
            l[i]=max(nums[i]+l[i-2],l[i-1])
        return l[n-1]
        
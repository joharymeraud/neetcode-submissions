class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        if n==2:
            return max(nums)
        def liste(nums):
            n=len(nums)
            l=[0 for i in range(n)]

            l[0]=nums[0]
            l[1]=max(nums[1],nums[0])
            for i in range(2,n):
                l[i]=max(l[i-1],nums[i]+l[i-2])
            return l 
            
        l1=liste(nums[:-1])
        l2=liste(nums[1:])
        return max(l1[-1],l2[-1])
        
        


        
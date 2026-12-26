class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        n=len(nums)
        S = sum(nums)

        if S % 2 == 1:
            return False
        target = S // 2

        tab=[ [0 for j in range(target+1)] for i in range(n)]
        

        for i in range(n):
            for j in range(target+1):
                if i ==0:
                    tab[i][j]= (nums[i]==j)
                elif j<nums[i]:
                    tab[i][j]= (tab[i-1][j])
                else:
                    tab[i][j]= (tab[i-1][j-nums[i]] or tab[i-1][j])
        return tab[n-1][target]
        


        
            
        

        


        
        

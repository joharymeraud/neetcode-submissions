class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n=len(cost)
        l=[0 for i in range(n)]
        l[n-1],l[n-2]=cost[n-1],cost[n-2]
        for i in range(n-3,-1,-1):
            l[i]=cost[i]+min(l[i+1],l[i+2])
        return min(l[1],l[0])

        
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxarea=0
        cur=0
        
        l=len(grid[0])
        L=len(grid)
        moves=[(0,1),(1,0),(-1,0),(0,-1)]

        def visitIsland(i,j):
            nonlocal maxarea, cur
            if not (0<=i<L and 0<=j<l) or grid[i][j]==0:
                return
            else:
                grid[i][j]=0
                cur+=1
                for di,dj in moves:
                    visitIsland(i+di,j+dj)
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    visitIsland(i,j)
                    if cur>=maxarea:maxarea=cur
                    cur=0

        return maxarea                

        
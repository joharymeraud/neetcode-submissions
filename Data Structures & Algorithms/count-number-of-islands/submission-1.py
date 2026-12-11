class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        l=len(grid[0])
        L=len(grid)
        moves = [(0,-1),(0,1),(1,0),(-1,0)]
        seen=set()
        tot=0

        def visitIsland(i,j):
            if not (0<=i<L and 0<=j<l) or grid[i][j] == '0' or (i,j) in seen:
                return 
            else:
                seen.add((i,j))
                for di,dj in moves:
                    visitIsland(i+di,j+dj)
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i,j) not in seen:
                    tot+=1
                    visitIsland(i,j)
        
        return tot




        
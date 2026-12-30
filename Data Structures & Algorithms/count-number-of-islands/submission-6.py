class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #input list of string list
        #output int
        #approach
            #dfs time O(m*n) space O(n*m)
        row = len(grid)
        col = len(grid[0])
        direction = [(1,0), (0,1), (-1, 0), (0, -1)]
        island = 0

        def dfs(r, c):
            if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] == "0":
                return
            grid[r][c] = "0"
            for dr, dc in direction:
                dfs(r + dr, c + dc)




        for r in range(row):
            for c in range(col):
                if grid[r][c] == "1":
                    dfs(r, c)
                    island += 1
        return island


        
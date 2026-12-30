class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #input list of int list
        #output: list of int list
        #approach
            #brute force time O(m*n)^2 space (m*n)
            #dfs time(m*n) space(m*n): reverse the water flor direction
            #bfs time(m*n) space(m*n)
        #clarification/edge case/constraint: 
            #heights cant be empty?
            #no neg? 
            #no zero?
        row = len(heights)
        col = len(heights[0])
        direction = [(1,0), (0, 1), (-1, 0), (0, -1)]

        def dfs(r, c, visited):
            visited.add((r, c))
            for dx, dy in direction:
                x = r + dx
                y = c + dy
                if x < 0 or x >= row or y < 0 or y >= col or(x, y) in visited or  heights[r][c] > heights[x][y]:
                    continue

                dfs(x, y, visited)
                


        pacific, atlantic = set(), set()

        for i in range(row):  dfs(i, 0, pacific)
        for j in range(col): dfs(0, j, pacific)
        for i in range(row): dfs(i, col - 1, atlantic)
        for j in range(col): dfs(row - 1, j, atlantic)


        



        return list(pacific & atlantic)
        
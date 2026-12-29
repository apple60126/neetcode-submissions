class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row = len(heights)
        col = len(heights[0])
        direction = [(0,1), (1, 0), (-1, 0), (0, -1)]

        def dfs(r, c, visited):
            visited.add((r, c))
            for dx, dy in direction:
                x, y = r + dx, c + dy
                if 0 <= x < row and 0 <= y < col and (x, y) not in visited and heights[x][y] >= heights[r][c]:
                    dfs(x, y, visited)
        
        pacific, atlantic = set(), set()
        for i in range(col): dfs(0, i, pacific)
        for j in range(row): dfs(j, 0, pacific)
        for i in range(row): dfs(i, col - 1, atlantic)
        for j in range(col): dfs(row - 1, j, atlantic)

        return list(pacific & atlantic)


            




        
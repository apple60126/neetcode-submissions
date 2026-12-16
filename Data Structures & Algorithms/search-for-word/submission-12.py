class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row = len(board)
        col = len(board[0])
        seen = set()

        def dfs(r, c, i):
            if i == len(word):
                return True
            if i > len(word) or r > row - 1 or c > col - 1 or c <0 or r < 0 or board[r][c] != word[i] or (r,c) in seen:
                return False
           
            
            
            seen.add((r,c))
            res = (dfs(r + 1, c, i + 1) or 
                dfs(r - 1, c, i + 1) or
                dfs(r , c + 1, i + 1) or
                dfs(r, c - 1, i + 1))
            seen.remove((r,c))
            return res
        
        for c in range(col):
            for r in range(row):
                if dfs(r, c, 0):
                    return True
        return False


        



        
        



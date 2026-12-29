class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

    def addWord(self, word):
        curr = self
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            curr = curr.children[w]
        curr.word = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        for w in words: 
            root.addWord(w)
        
        row = len(board)
        col = len(board[0])
        res, visit = set(), set()

        def dfs(r, c, node, word):
            if r < 0 or r >= row or c < 0 or c >= col or (r, c) in visit or board[r][c] not in node.children:
                return False
            
            visit.add((r, c))
            node = node.children[board[r][c]]
            word += board[r][c]
            if node.word:
                res.add(word)
            
            dfs(r+1, c, node, word)
            dfs(r-1, c, node, word)
            dfs(r, c+1, node, word)
            dfs(r, c-1, node, word)
            visit.remove((r, c))

        for r in range(row):
            for c in range(col):
                dfs(r, c, root, "")
        
        return list(res)






        




        
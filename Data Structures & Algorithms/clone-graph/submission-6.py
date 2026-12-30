"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #input graph (node and edges)
        #output graph (node and edges)
        #approach
            #dfs time O(v+e) space O(v)
            #bfs
        oldToNew = {}

        def dfs(node):
            if node in oldToNew:
                return oldToNew[node]

            copy = Node(node.val)
            oldToNew[node] = copy

            for nei in node.neighbors:
                nei_copy = dfs(nei)
                copy.neighbors.append(nei_copy)
            
            return copy
        return dfs(node) if node else None

        
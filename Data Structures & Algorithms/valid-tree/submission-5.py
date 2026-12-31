class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #input: int, list of int list
        #output: boolean
        #clarification/edge case/constraints: 
            #a valid tree is all nodes connected and no loop
        #approach
            #dfs to detect loop and length == n
        adj = {i:[] for i in range(n)}
        for e1, e2 in edges:
            adj[e1].append(e2)
            adj[e2].append(e1)
        
        visit = set()
        def dfs(i, prev):
            if i in visit:
                return False

            visit.add(i)
            for j in adj[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            return True
            
    

     
        return dfs(0, -1) and len(visit) == n
        
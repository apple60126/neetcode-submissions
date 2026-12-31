class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        #input: int, list of int
        #output: boolean
        #approach 
            #brute force: time O(V*(v+e)) space O(v+e)
            #dfs: time O(v + e) space O(v+e) to detect if loop. if loop, return false
        #edge
        preMap = {i:[] for i in range(numCourses)}
        for p, c in prerequisites:
            preMap[p].append(c)
        
        visit = set()
        def dfs(c):
            if c in visit:
                return False
            if preMap[c] == []:
                return True 
            visit.add(c)
            for p in preMap[c]:
                if not dfs(p):
                    return False
            visit.remove(c)
            preMap[c] = []
            return True


        for i in range(numCourses):
            if not dfs(i):
                return False
        return True


        
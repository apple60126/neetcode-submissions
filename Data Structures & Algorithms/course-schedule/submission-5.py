class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #input int, list of list
        #output boolean
        #approach
            #brute force time V*(V+E) space O(v+e)
            #dfs time o(V+E) space o(v+e)

        preMap = {i:[] for i in range(numCourses)}
        for c, p in prerequisites:
            preMap[c].append(p)

        visit = set()

        def dfs(crs):
            if crs in visit:
                return False
            if preMap[crs] == []:
                return True
            visit.add(crs)
            for p in preMap[crs]:
                if not dfs(p):
                    return False
            visit.remove(crs)
            preMap[crs] = []
            return True

            

        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True

       
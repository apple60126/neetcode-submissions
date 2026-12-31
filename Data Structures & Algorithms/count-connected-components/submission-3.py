class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        par = [i for i in range(n)]
        size = [1] * n

        def find(node):
            while node != par[node]:
                node = par[node]
            return node

    #     def find(person):
            # while person != par[person]:    # person reports to someone else
            #     person = par[person]        # go to who they report to
            # return person                   # reports to themselves: the boss
        def union(node1, node2):
            p1, p2 = find(node1), find(node2)
            if p1 == p2:
                return 0
            if size[p2] > size[p1]:
                par[p1] = p2
                size[p2] += size[p1]
            else:
                par[p2] = p1
                size[p1] += size[p2]
            return 1



        cnt = n
        for e1, e2 in edges:
            cnt -= union(e1, e2)
        return cnt

            
        
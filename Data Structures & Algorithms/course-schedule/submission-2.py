class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # build an adj list for each course with its pre req
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        for a,b in prerequisites:
            adj[a].append(b)

        # do dfs and keep track of nodes we have seen
        def dfs(node, seen) -> bool:
            # if node is in seen then it is a cycle - return False
            if node in seen:
                return False
            
            seen.add(node)
            for p in adj[node]:
                adj[node].remove(p)
                r = dfs(p,seen)
                if not r:
                    return False
            seen.remove(node)
            return True
        
        for course in adj:
            seen = set()
            seen.add(course)

            for p in adj[course]:
                r = dfs(p,seen)
                if not r:
                    return False
        return True

        '''
            {
                0 : [1]
                1 : [3]
                2 : [3,5]
                3 : [4]
                4 : [5]
                5 : []
            }
            prerequisites = [[0,1],[1,2],[2,3],[2,5],[4,5],[3,4]]
            This situation is a cycle
            If we have a cycle then we return false
            We can do a dfs
        '''
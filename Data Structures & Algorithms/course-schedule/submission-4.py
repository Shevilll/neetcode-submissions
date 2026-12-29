class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs] .append(pre)
            
        visit = set()
        def dfs(crs):
            if crs in visit:
                return False

            if preMap[crs] == []:
                return True


            visit.add(crs)

            for pre in preMap[crs]:
                if not dfs(pre):
                    return False

            visit.remove(crs)    


            preMap[crs] = []

            return True
                

                


        for c in range(numCourses) :
            if not dfs(c):
                return False


        return True               


            







































        
        # def dfs(i):
        #     if i in path:
        #         return False
        #     if i in visit:
        #         return True

        #     path.add(i)
        #     visit.add(i)

        #     for nei in adj[i]:
        #         if nei in path:
        #             return False
        #         dfs(nei)

        #     path.remove(i)
        #     return True

        
        # adj = {i:[] for i in range(numCourses)}

        # for u, v in prerequisites:
        #     adj[u].append(v)

        # path = set()
        # visit = set()

        # for i in range(numCourses):
        #     if not dfs(i):
        #         return False

        # return True
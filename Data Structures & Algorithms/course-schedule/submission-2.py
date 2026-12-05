class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visited = set()

        def dfs(i):
            if preMap[i] == []:
                return True

            if i in visited:
                return False

            visited.add(i)

            for r in preMap[i]:
                if not dfs(r):
                    return False

            visited.pop()
            preMap[i] = []

            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True
       
        
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Topological sort 
        mst = []
        # Prep
        adjList = {}
        for i in range(numCourses):
            adjList[i] = []
        for crs,pre in prerequisites:
            adjList[crs].append(pre)
        print(adjList)

        # We will keep a count of visited courses
        visited = set()
        output = []
        cycle = set()

        def dfs(course):
            # Base cases 
            if course in visited:
                return True
            if course in cycle:
                return False
            cycle.add(course)
            for pre in adjList[course]:
                if dfs(pre) == False:
                    return False
            cycle.remove(course)
            visited.add(course)
            output.append(course)
            return True
            
        for crs in range(numCourses):
            if dfs(crs) == False:
                return []
        return output
        
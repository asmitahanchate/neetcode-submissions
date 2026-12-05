class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Create an adjList with course and list of prereqs
        # Toplogical sort DAG
        adjList = {}
        for i in range(numCourses):
            adjList[i] = []
        for course,pre in prerequisites:
            adjList[course].append(pre)
        visited = set()
        def dfs(course):
            if course in visited:
                return False
            # No neighbors or no prereqs for a course
            if adjList[course] == []:
                return True
            visited.add(course)
            for pre in adjList[course]:
                if not dfs(pre):
                    return False
            # Remove from visited because we already saw the course
            visited.remove(course)
            return True
        for course in range(numCourses):
            # Call dfs for each course
            if not dfs(course):
                return False
        return True  

        
        

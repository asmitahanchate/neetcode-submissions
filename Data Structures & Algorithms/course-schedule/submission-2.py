class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # # Create an adjList with course and list of prereqs
        # # Toplogical sort DAG
        # adjList = {}
        # for i in range(numCourses):
        #     adjList[i] = []
        # for course,pre in prerequisites:
        #     adjList[course].append(pre)
        # visited = set()
        # def dfs(course):
        #     if course in visited:
        #         return False
        #     # No neighbors or no prereqs for a course
        #     if adjList[course] == []:
        #         return True
        #     visited.add(course)
        #     for pre in adjList[course]:
        #         if not dfs(pre):
        #             return False
        #     # Remove from visited because we already saw the course
        #     visited.remove(course)
        #     return True
        # for course in range(numCourses):
        #     # Call dfs for each course because what if all courses sare not connected?
        #     if not dfs(course):
        #         return False
        # return True  


        adjList = {}
        for i in range(numCourses):
            adjList[i] = []
        for course,pre in prerequisites:
            adjList[course].append(pre)
        q = deque()
        res = []
        indegree = [0] * numCourses
        for i in range(numCourses):
            # Go through neigbors 
            for nei in adjList[i]:
                indegree[nei] += 1
        # Add nodes with indegree 0 to the queue
        for i in range(numCourses):
            if indegree[i] == 0: q.append(i)
        # Kahn's algo
        while q:
            node = q.popleft()
            res.append(node)
            for nei in adjList[node]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)

        return True if len(res) == numCourses else False

        # Time complexity - O(V+E)




        
        

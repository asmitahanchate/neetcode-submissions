class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Let me think of this as a graph
        # Min time taken can also be thought of as the shortest path
        # First I will make an adj list
        adjList = {}
        for i in range(1,n+1):
            adjList[i] = []
        for src,dst,time in times:
            adjList[src].append((time,dst))
        
        shortest = {}
        # Min heap will have time taken,node
        minHeap = [(0,k)]

        while minHeap:
            w1,n1 = heapq.heappop(minHeap)
            if n1 in shortest:
                continue
            shortest[n1] = w1

            # Now traverse the neighbors
            for w2,n2 in adjList[n1]:
                if n2 not in shortest:
                    heapq.heappush(minHeap,(w1+w2,n2))
        
        if len(shortest) < n:
            return -1      
        # Min time for signal to be recieved to all nodes is max time it takes
        # To reach to any node because that will be the last to recieve     
        return max(shortest.values())

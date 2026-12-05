class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        # Bidirectional graph
        # Build an adjList and compare if in shortest we 
        # compare the max and then put max probability

        #Prep
        adjList = {}
        for i in range(n):
            adjList[i] = []

        for idx, (src,dst) in enumerate(edges):
            adjList[src].append((succProb[idx],dst))
            adjList[dst].append((succProb[idx],src))
        
        # Dikjikstra's algo

        shortest = {}
        # To convert minHeap to maxHeap we push/pop negative values
        # Instead of 0 we do -1 as 100% probability
        maxHeap = [(-1,start_node)]
        while maxHeap:
            t1,n1 = heapq.heappop(maxHeap)
            t1 = -(t1)
            if n1 in shortest:
                continue
            shortest[n1] = t1
            for t2,n2 in adjList[n1]:
                if n2 not in shortest:
                    heapq.heappush(maxHeap,(-(t1*t2),n2))
        return shortest.get(end_node, 0)

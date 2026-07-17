import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = {i: [] for i in range(1, n + 1)}
        for u, v, w in times:
            adj[u].append([v, w])

        minHeap = [(0, k)] 
        visit = set()
        t = 0

        while minHeap:
            time, node = heapq.heappop(minHeap)

            if node in visit:
                continue
            
            visit.add(node)
            t = max(t, time) 

            for neighbor, weight in adj[node]:
                if neighbor not in visit:
                    new_time = time + weight
                    heapq.heappush(minHeap, (new_time, neighbor))

        return t if len(visit) == n else -1
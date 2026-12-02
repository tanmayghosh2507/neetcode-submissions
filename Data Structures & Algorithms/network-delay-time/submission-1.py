class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        heap = []
        dist = [float("inf")] * (n+1)
        heapq.heappush(heap, (0, k))
        dist[k] = 0

        adj_map = defaultdict(list)
        for u, v, t in times:
            adj_map[u].append((v, t))

        while heap:
            d, node = heapq.heappop(heap)
            for next_node, weight in adj_map[node]:
                if dist[next_node] < d + weight:
                    continue
                
                new_d = d + weight
                if new_d < dist[next_node]:
                    dist[next_node] = min(new_d, dist[next_node])
                    heapq.heappush(heap, (dist[next_node], next_node))
        
        time = 0
        for i in range(1, n+1):
            if dist[i] == float("inf"):
                return -1
            time = max(time, dist[i])

        return time
        


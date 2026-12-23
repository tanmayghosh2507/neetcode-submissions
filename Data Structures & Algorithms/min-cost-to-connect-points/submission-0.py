class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj_map = defaultdict(list)

        for i in range(n):
            x1 = points[i][0]
            y1 = points[i][1]
            for j in range(i+1, n):
                x2 = points[j][0]
                y2 = points[j][1]
                dist = abs(x1-x2) + abs(y1-y2)
                adj_map[i].append([dist, j])
                adj_map[j].append([dist, i])

        visited = set()
        cost = 0
        heap = [[0, 0]]
        while len(visited) < n:
            dist, i = heapq.heappop(heap)
            if i in visited:
                continue
            
            cost += dist
            visited.add(i)
            for c, neighbor in adj_map[i]:
                if neighbor not in visited:
                    heapq.heappush(heap, [c, neighbor])

        return cost
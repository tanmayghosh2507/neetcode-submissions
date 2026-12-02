class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        heap = []
        adj_map = defaultdict(list)
        for s, dest, cost in flights:
            adj_map[s].append((dest, cost))
        
        cheapest = defaultdict(int)
        heapq.heappush(heap, (0, src, 0))
        while heap:
            cost, current_airport, stops = heapq.heappop(heap)
            if current_airport == dst:
                return cost

            if stops > k:
                continue
            
            if (current_airport, stops) in cheapest and cheapest[(current_airport, stops)] <= cost:
                continue

            cheapest[(current_airport, stops)] = cost

            for next_airport, ticket in adj_map[current_airport]:
                heapq.heappush(heap, (cost + ticket, next_airport, stops + 1))
        
        return -1
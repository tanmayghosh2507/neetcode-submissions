class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = []
        time = 0

        task_map = defaultdict(int)
        for task in tasks:
            task_map[task] += 1

        for key, value in task_map.items():
            heap.append((-value, key))
        
        heapq.heapify(heap)

        while heap:
            removed_items = []
            for _ in range(n+1):
                if not heap and not removed_items:
                    return time
                
                if not heap:
                    time += 1
                    continue
                
                freq, item = heapq.heappop(heap)
                time += 1
                if freq == -1:
                    continue
                
                removed_items.append((freq + 1, item))
            
            for removed_item in removed_items:
                heapq.heappush(heap, removed_item)
        
        return time
        

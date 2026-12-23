class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key = lambda x : x[0])
        answers = {}
        heap = []
        i = 0

        for query in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= query:
                heapq.heappush(heap, [intervals[i][1] - intervals[i][0] + 1, intervals[i][1]])
                i += 1
            
            while heap and heap[0][1] < query:
                heapq.heappop(heap)

            if heap:
                answers[query] = heap[0][0]
            else:
                answers[query] = -1

        res = []
        for q in queries:
            res.append(answers[q])
        
        return res
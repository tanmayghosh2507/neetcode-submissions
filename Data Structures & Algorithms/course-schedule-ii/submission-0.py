class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegrees = defaultdict(int)
        adj_map = defaultdict(list)

        for dependent, dependency in prerequisites:
            adj_map[dependency].append(dependent)
            indegrees[dependent] += 1
        
        queue = deque()
        for course in range(numCourses):
            if indegrees[course] == 0:
                queue.append(course)
        
        result_order = []
        while queue:
            current = queue.popleft()
            result_order.append(current)
            for next_course in adj_map[current]:
                indegrees[next_course] -= 1
                if indegrees[next_course] == 0:
                    queue.append(next_course)
        
        return result_order if len(result_order) == numCourses else []
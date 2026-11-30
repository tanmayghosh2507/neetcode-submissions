class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n == 0:
            return True

        adj_list = defaultdict(list)
        for edge in edges:
            adj_list[edge[0]].append(edge[1])
            adj_list[edge[1]].append(edge[0])
        
        visited = set()
        
        def dfs(node, parent):
            visited.add(node)

            for neighbor in adj_list[node]:
                if neighbor == parent:
                    continue

                if neighbor in visited or not dfs(neighbor, node):
                    return False
            
            return True
        
        if not dfs(0, -1):
            return False

        return len(visited) == n
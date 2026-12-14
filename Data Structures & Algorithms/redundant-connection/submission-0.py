class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
    

    def find_parent(self, node: int) -> int:
        if self.parent[node] == node:
            return node
        
        return self.find_parent(self.parent[node])
    

    def union(self, x: int, y: int) -> bool:
        x_parent = self.find_parent(x)
        y_parent = self.find_parent(y)

        if x_parent == y_parent:
            return False
        
        if self.size[y_parent] > self.size[x_parent]:
            x_parent, y_parent = y_parent, x_parent
        
        self.parent[y_parent] = x_parent
        self.size[x_parent] += self.size[y_parent]
        return True
        

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        dsu = DSU(n)
        for edge in edges:
            source = edge[0] - 1
            dest = edge[1] - 1
            if not dsu.union(source, dest):
                return edge
            
        return None

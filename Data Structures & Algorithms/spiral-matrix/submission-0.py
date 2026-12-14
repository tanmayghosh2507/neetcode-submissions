class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        dirs = [(0,1), (1,0), (0,-1), (-1,0)]
        rows = len(matrix)
        cols = len(matrix[0])
        current_dir = 0
        x, y = 0, 0
        visited = set()
        visited.add((x, y))
        result.append(matrix[x][y])

        while len(result) < rows * cols:
            dx, dy = dirs[current_dir]
            if 0 <= x + dx < rows and 0 <= y + dy < cols and (x+dx, y+dy) not in visited:
                x += dx
                y += dy
                result.append(matrix[x][y])
                visited.add((x, y))
            else:
                current_dir = (current_dir + 1) % 4
        
        return result
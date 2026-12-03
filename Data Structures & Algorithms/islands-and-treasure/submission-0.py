class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        dirs = [(0,1), (0,-1), (1,0), (-1,0)]
        rows = len(grid)
        cols = len(grid[0])

        def is_valid(r, c):
            return 0 <= r < rows and 0 <= c < cols

        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r, c, 0))

        while queue:
            r, c, d = queue.popleft()
            for dx, dy in dirs:
                x = r + dx
                y = c + dy
                if is_valid(x, y) and grid[x][y] == 2147483647:
                    grid[x][y] = min(d + 1, grid[x][y])
                    queue.append((x, y, grid[x][y]))
        
        
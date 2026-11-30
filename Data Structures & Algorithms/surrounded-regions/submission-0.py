class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board:
            return
        
        visited = set()
        rows = len(board)
        cols = len(board[0])

        def is_valid(row, col):
            if 0 <= row < rows and 0 <= col < cols:
                return True
            
            return False

        dirs = [(0,1), (0,-1), (1,0), (-1,0)]
        def dfs(x, y):
            visited.add((x, y))
            for dx, dy in dirs:
                new_x = x + dx
                new_y = y + dy
                if is_valid(new_x, new_y) and board[new_x][new_y] == 'O' and (new_x, new_y) not in visited:
                    dfs(new_x, new_y)

        # identify all '0' cells on edge and start dfs from there
        for row in range(rows):
            for col in range(cols):
                if (row == 0 or col == 0 or row == rows-1 or col == cols-1) and board[row][col] == 'O':
                    dfs(row, col)

        # mark all non visited '0' cells to 'X'
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 'O' and (row, col) not in visited:
                    board[row][col] = 'X'
        
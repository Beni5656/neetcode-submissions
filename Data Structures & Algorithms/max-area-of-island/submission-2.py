class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        columns = len(grid[0])
        maxArea = 0

        for row in range(rows):
            for col in range(columns):
                if grid[row][col] == 1:
                    maxArea = max(maxArea, self.dfs(grid, row, col, rows, columns))
        
        return maxArea

    def dfs(self, grid, row, col, rows, columns) -> int:
        if grid[row][col] == 1:
            grid[row][col] = 0
            count = 1

            if row < rows - 1:
                count += self.dfs(grid, row + 1, col, rows, columns)
            if row > 0:
                count += self.dfs(grid, row - 1, col, rows, columns)
            if col < columns - 1:
                count += self.dfs(grid, row, col + 1, rows, columns)
            if col > 0:
                count += self.dfs(grid, row, col - 1, rows, columns)

            return count
        else:
            return 0


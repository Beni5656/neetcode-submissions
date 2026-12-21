class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        columns = len(grid[0])
        rows = len(grid) 
        numIslands = 0

        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == "1":
                    self.dfs(grid, row, column, rows, columns)
                    numIslands += 1
        
        return numIslands

    def dfs(self, grid, row, column, rows, columns) -> None:
        if grid[row][column] == "1":
            grid[row][column] = "0"
        else:
            return;
            
        if row < rows - 1:
            self.dfs(grid, row + 1, column, rows, columns)
        if column < columns - 1:
            self.dfs(grid, row, column + 1, rows, columns)
        if row > 0:
            self.dfs(grid, row - 1, column, rows, columns)
        if column > 0:
            self.dfs(grid, row, column - 1, rows, columns)
        

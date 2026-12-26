class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_islands = 0
        num_rows = len(grid)
        num_cols = len(grid[0])
        directions = [
            [-1,0],[1,0],[0,-1],[0,1]
        ]

        def dfs(x, y):
            if x < 0 or x >= num_rows or y < 0 or y >= num_cols or grid[x][y] == "0":
                return
            
            grid[x][y] = "0"
            for d in directions:
                dfs(x+d[0], y+d[1])

        for x in range(num_rows):
            for y in range(num_cols):
                if grid[x][y] == "0":
                    continue

                dfs(x, y)
                num_islands += 1

        return num_islands
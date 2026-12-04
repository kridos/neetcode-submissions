class Solution:

    def bfs(self, i, j, grid, visited):
        if (i, j) in visited:
            return 0
        
        self.bfs_helper(i,j, grid, visited)
        return 1

    def bfs_helper(self, i, j, grid, visited):
        if i >= 0 and i < len(grid) and j >= 0 and j < len(grid[0]) and grid[i][j] == "1":
            visited.add((i, j))
            if (i + 1, j) not in visited:
                self.bfs_helper(i + 1, j, grid, visited)

            if (i, j + 1) not in visited:
                self.bfs_helper(i, j + 1, grid, visited)

            if (i - 1, j) not in visited:
                self.bfs_helper(i - 1, j, grid, visited)

            if (i , j - 1) not in visited:
                self.bfs_helper(i, j - 1, grid, visited)


    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        num_islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    num_islands += self.bfs(i,j, grid, visited)

        return num_islands
                
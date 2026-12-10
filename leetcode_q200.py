# class Solution(object):
#     def numIsland(self, grid):
#         if not grid:
#             return 0

#         rows, cols = len(grid), len(grid[0])
#         visited = set()
#         islands = 0

#         def dfs(r, c):
#             if (r < 0 or r >= rows or
#                 c < 0 or c >= cols or
#                 grid[r][c] == '0' or
#                 (r, c) in visited):
#                 return
#             visited.add((r, c))
#             dfs(r + 1, c)
#             dfs(r - 1, c)
#             dfs(r, c + 1)
#             dfs(r, c - 1)

#         for r in range(rows):
#             for c in range(cols):
#                 if grid[r][c] == '1' and (r, c) not in visited:
#                     dfs(r, c)
#                     islands += 1

#         return islands

class Solution(object):
    def numIslands(self, grid):
        rows, cols = len(grid), len(grid[0])
        def sink(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
                return
            grid[r][c] = '0'  # Mark as visited
            sink(r + 1, c)
            sink(r - 1, c)
            sink(r, c + 1)
            sink(r, c - 1)
        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1':
                    count += 1
                    sink(r, c)
        return count
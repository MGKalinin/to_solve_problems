import collections
from typing import List


# Max Area of Island
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        rows,cols = len(grid), len(grid[0])
        area = 0

        #def bfs
        def bfs(row,col):
            q = collections.deque()
            q.append((row,col))
            visited.add((row,col))
            temp_area = 1 # одна клетка уже найдена
            while q:
                row, col = q.popleft()
                direction = [[1,0],[-1,0],[0,1],[0,-1]]
                for dr,dc in direction:
                    r,c = dr+row, dc+col
                    if  r in range(rows) and c in range(cols) and (r,c) not in visited and grid[r][c] == 1:
                        temp_area +=1 # посчитали
                        q.append((r, c)) # добавили в очередь
                        visited.add((r,c)) # добавили в посещённые

            return temp_area


        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and grid[row][col] not in visited:
                    area = max(bfs(row,col),area)
        return area


grid = [
    [0, 1, 1, 0, 1],
    [1, 0, 1, 0, 1],
    [0, 1, 1, 0, 1],
    [0, 1, 0, 0, 1]
]

# Output: 6
print(Solution().maxAreaOfIsland(grid))

import collections
from typing import List


# Number of Islands
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:


grid = [
    ["0","1","1","1","0"],
    ["0","1","0","1","0"],
    ["1","1","0","0","0"],
    ["0","0","0","0","0"]
  ]

# Output: 1

print(Solution().numIslands(grid))

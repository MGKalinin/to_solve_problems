import collections
from typing import List

from IPython.core.magics.code import range_re  # лишний автоимпорт, можно удалить


# Max Area of Island
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:


grid = [
  [0,1,1,0,1],
  [1,0,1,0,1],
  [0,1,1,0,1],
  [0,1,0,0,1]
]

# Output: 6

print(Solution().maxAreaOfIsland(grid))

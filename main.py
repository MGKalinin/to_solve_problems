import collections
from typing import List

#Flood Fill
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        q = collections.deque()
        example = image[sr][sc]#шаблон сравнения
        direction = [[1,0],[-1,0],[0,1],[0,-1]]#направления шагов
        q.append((sr,sc))
        visited = set()#посещённые
        visited.add((sr,sc))
        image[sr][sc] = color#закрасили стартовую

        while q:
            sr,sc = q.popleft()#достали из очереди
            for dr,dc in direction:
                nr,nc = dr + sr, dc + sc
                if 0<=nr<len(image) and 0<=nc<len(image[0]) and (nr,nc) not in visited and image[nr][nc] == example:
                    q.append((nr,nc))
                    visited.add((nr,nc))
                    image[nr][nc] = color
        return image


image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
sr = 1
sc = 1
color = 2
#[[2,2,2],[2,2,0],[2,0,1]]

print(Solution().floodFill(image, sr, sc, color))

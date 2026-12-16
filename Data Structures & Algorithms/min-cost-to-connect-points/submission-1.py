class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        '''
        Har point har point se connected he, points are in range 0, n-1
        Hum start karte with 0th node cost i.e dist to itself is 0
        Hum then min_heap me usko push kar dete hain. Visited set is most important here
        uske bina cycles ban jayengi

        ab jab tak min heap he. we pop. agar point visited me nai he toh we add its cost, i.e dist to 
        reach point. otherwise continue

        ab between 0, n-1 hum sare numbers ko check karke dekhte he hain ki koi na connected point he 
        remember point compltely connected he jab uski cost add kar di gai ho. Varna possible he ki 
        heap me already pada ho point se connection jiski value jyada he. Finally jaise hi visited ka 
        size  = n , we return toatal_cost
        '''
        import heapq
from typing import List

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        min_heap = [(0, 0)]  # (manhattan_dist, point_index)
        visited = set()
        total_cost = 0

        while len(visited) < n:
            cost, i = heapq.heappop(min_heap)
            if i in visited:
                continue
            visited.add(i)
            total_cost += cost

            x1, y1 = points[i]
            for j in range(n):
                if j not in visited:
                    x2, y2 = points[j]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    heapq.heappush(min_heap, (dist, j))

        return total_cost

            
        


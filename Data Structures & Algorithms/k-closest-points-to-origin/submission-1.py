# lc 973
import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        n, h = len(points), []
        print(f"points {points} length {n}\n\n")
        # loop n times to parse coords in points - n*log(k)
        for i in range(n):
            x, y = points[i][0], points[i][1]
            # calculate the dist to the origin
            eDist = math.sqrt(
                ( (x-0)*(x-0) ) + ( (y-0)*(y-0) ) 
            )
            print(f"i {i} coord {(x,y)} e-dist {eDist}")
            # push to heapq with metadata in dict, key coord value list of size two
            heapq.heappush(
                h, 
                ( -eDist, [x,y] )
                )
            print(f"heapq {h}")
            if len(h) > k:
                heapq.heappop(h)
        # pop k times from heapq - O(k)
        res = []
        for _ in range(k):
            edist, coord = heapq.heappop(h)
            res.append(coord)
        print(f"res {res}")
        return res
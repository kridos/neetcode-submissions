import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        if k >= len(points):
            return points
        
        def distance(x1, y1, x2, y2):
            return ((x1 - x2)**2 + (y1 - y2)**2) ** 0.5

        heap = []

        for point in points:
            newDistance = distance(point[0], point[1], 0, 0)

            heapq.heappush_max(heap, (newDistance, point))
            if len(heap) > k:
                heapq.heappop_max(heap)

        return [point for dist, point in heap]
        
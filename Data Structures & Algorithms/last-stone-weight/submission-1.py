import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        heapq.heapify_max(stones)
        
        
        while stones:
            print(stones)
            if len(stones) == 1:
                return stones[0]

            largest = heapq.heappop_max(stones)
            second = heapq.heappop_max(stones)

            if largest > second:
                heapq.heappush_max(stones, largest - second)

        
        return 0
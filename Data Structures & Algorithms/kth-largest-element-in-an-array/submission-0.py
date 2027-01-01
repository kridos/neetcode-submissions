from collections import defaultdict

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        counter = defaultdict(int)

        for num in nums:
            heapq.heappush(heap, (num, counter[num]))
            counter[num] += 1

            if len(heap) > k:
                heapq.heappop(heap)

        return heap[0][0]
                

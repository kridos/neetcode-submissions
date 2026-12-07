import math
class Solution:
    def kokoChecker(self, piles, h, k):
        hoursNeeded = 0
        for num in piles:
            hoursNeeded += math.ceil(num / k)

        return hoursNeeded <= h

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxVal = max(piles)

        left = 1
        right = maxVal

        bestk = maxVal

        while left <= right:
            middle = left + (right - left) // 2

            if self.kokoChecker(piles, h, middle):
                bestk = middle

                right = middle - 1

            else:
                left = middle + 1

        return bestk

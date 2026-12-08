class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        if len(prices) == 1:
            return 0

        profit = 0

        slow = 0
        fast = 1

        while slow < len(prices) and fast < len(prices):
            if prices[fast] < prices[slow]:
                slow = fast
                fast += 1
                

            else:
                profit = max(prices[fast] - prices[slow], profit)
                fast += 1

        return profit

            
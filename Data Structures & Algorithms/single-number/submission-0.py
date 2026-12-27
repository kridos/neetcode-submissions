class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        final_answer = 0

        for num in nums:
            final_answer = final_answer ^ num

        return final_answer
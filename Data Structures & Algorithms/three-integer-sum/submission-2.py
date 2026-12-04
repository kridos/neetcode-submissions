class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        triplets = []

        for i, num in enumerate(nums):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            if num > 0:
                break
            target = 0 - num

            inner_left = i + 1
            inner_right = len(nums) -1
            while inner_left < inner_right:
                if nums[inner_left] + nums[inner_right] == target:
                    triplets.append([nums[inner_left], nums[inner_right], num])

                    inner_left += 1
                    inner_right -= 1

                    while inner_left < inner_right and nums[inner_left - 1] == nums[inner_left]:
                        inner_left += 1

                    while inner_left < inner_right and nums[inner_right + 1] == nums[inner_right]:
                        inner_right -= 1

                elif nums[inner_left] + nums[inner_right] < target:
                    inner_left += 1
                else:
                    inner_right -= 1


        
        return triplets
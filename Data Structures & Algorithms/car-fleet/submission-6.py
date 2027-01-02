class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_speed_arr = [(pos, speed[i]) for i, pos in enumerate(position)]
        pos_speed_arr.sort(reverse = True)
        stack = []

        for pos, speed in pos_speed_arr:
            arrivalTime = (target - pos) / speed
            stack.append(arrivalTime)

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)
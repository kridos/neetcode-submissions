class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1:
            return 1

        
        dynamic = [0] * (n + 1)

        for i in range(1, n + 1):
            if i == 1:
                dynamic[i] = 1
            elif i == 2:
                dynamic[i] = 2

            else:
                dynamic[i] = dynamic[i - 2] + dynamic[i - 1]


        return dynamic[-1]
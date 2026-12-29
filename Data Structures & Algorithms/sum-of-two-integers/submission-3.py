class Solution:
    def getSum(self, a: int, b: int) -> int:
        biggestInt = 0x7FFFFFFF
        MASK = 0xFFFFFFFF
        
        carry = 0
        finalAnswer = 0

        for i in range(32):
            tempA = (a >> i) & 1
            tempB = (b >> i) & 1
            newVal = (tempA ^ tempB ^ carry) << i

            finalAnswer |= newVal
            carry = (tempA & tempB) | (tempB & carry) | (tempA & carry)

        if finalAnswer > biggestInt:
            return ~(finalAnswer ^ MASK)

        return finalAnswer
class Solution:
    def reverseBits(self, n: int) -> int:
        ret = 0

        for i in range(32):
            ret |= (((n & (1 << i)) >> i) << (32 - i))

        return ret // 2
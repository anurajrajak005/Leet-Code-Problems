import math


class Solution:
    def pivotInteger(self, n: int) -> int:
        total = n * (n + 1) // 2
        root = math.isqrt(total)
        return root if root * root == total else -1
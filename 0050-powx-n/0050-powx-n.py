class Solution:
    def myPow(self, x: float, n: int) -> float:
        def fast_pow(base: float, exp: int) -> float:
            result = 1.0
            curr = base
            while exp > 0:
                if exp & 1:
                    result *= curr
                curr *= curr
                exp >>= 1
            return result

        if n < 0:
            return 1.0 / fast_pow(x, -n)
        return fast_pow(x, n)
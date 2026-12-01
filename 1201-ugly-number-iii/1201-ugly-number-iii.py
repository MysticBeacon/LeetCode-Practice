
import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def lcm(x, y):
            return (x // math.gcd(x, y)) * y

        lcm_ab = lcm(a, b)
        lcm_bc = lcm(b, c)
        lcm_ac = lcm(a, c)
        lcm_abc = lcm(lcm_ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // lcm_ab
                    - x // lcm_bc
                    - x // lcm_ac
                    + x // lcm_abc)

        low, high = 1, 2 * 10**9

        while low < high:
            mid = (low + high) // 2

            if count(mid) >= n:
                high = mid
            else:
                low = mid + 1

        return low

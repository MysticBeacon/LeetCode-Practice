class Solution:
    def appealSum(self, s: str) -> int:
        last = {}  # stores the most recent index of each character
        total = 0
        cur = 0    # sum of appeals of all substrings ending at index i

        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            cur += i - prev
            total += cur
            last[ch] = i

        return total

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        m = len(s)
        n = len(t)

        # left[i] = last index in t used to match s[0:i]
        left = [-2] * (m + 1)
        left[0] = -1

        j = 0

        # Match prefixes from left to right
        for i in range(m):
            while j < n and t[j] != s[i]:
                j += 1

            if j == n:
                break

            left[i + 1] = j
            j += 1

        # right[i] = first index in t used to match s[i:m]
        right = [-2] * (m + 1)
        right[m] = n

        j = n - 1

        # Match suffixes from right to left
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Try replacing each character of s
        for i in range(m):

            if left[i] == -2 or right[i + 1] == -2:
                continue

            # Check whether at least one position
            # is available for the replaced character
            if left[i] + 1 < right[i + 1]:
                return True

        return False

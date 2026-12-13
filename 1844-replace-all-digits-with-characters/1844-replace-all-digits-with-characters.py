
class Solution:
    def replaceDigits(self, s: str) -> str:

        chars = list(s)

        for i in range(1, len(chars), 2):

            previous = chars[i - 1]
            shift = int(chars[i])

            chars[i] = chr(ord(previous) + shift)

        return "".join(chars)

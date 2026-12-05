
class Solution:
    def resultingString(self, s: str) -> str:

        stack = []

        for ch in s:

            if stack:

                top = stack[-1]

                # Check if characters are consecutive
                if abs(ord(ch) - ord(top)) == 1 or abs(ord(ch) - ord(top)) == 25:

                    stack.pop()

                else:
                    stack.append(ch)

            else:
                stack.append(ch)

        return "".join(stack)

from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        # 1. Subtract the sum of all subarray minimums
        stack = []
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] >= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans -= nums[mid] * (mid - left) * (right - mid)
            stack.append(right)

        # 2. Add the sum of all subarray maximums
        stack.clear()
        for right in range(n + 1):
            while stack and (right == n or nums[stack[-1]] <= nums[right]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans += nums[mid] * (mid - left) * (right - mid)
            stack.append(right)

        return ans
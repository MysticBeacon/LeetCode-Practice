from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n
            
        # left[i]: length of the longest arithmetic subarray ending at index i
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
                
        # right[i]: length of the longest arithmetic subarray starting at index i
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
                
        # Case 1: No replacement needed
        ans = max(left)
        
        for i in range(n):
            # Case 2: Replace nums[i] to extend the arithmetic subarray ending at i - 1
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
                
            # Case 3: Replace nums[i] to extend the arithmetic subarray starting at i + 1
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
                
            # Case 4: Replace nums[i] to bridge left (ending at i - 1) and right (starting at i + 1)
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                # For a single element to sit cleanly between nums[i-1] and nums[i+1],
                # their difference must be even so the common difference d is an integer.
                if diff % 2 == 0:
                    d = diff // 2
                    
                    # Check if the left subarray matches common difference d
                    l_len = left[i - 1] if (i - 1 > 0 and nums[i - 1] - nums[i - 2] == d) else 1
                    
                    # Check if the right subarray matches common difference d
                    r_len = right[i + 1] if (i + 1 < n - 1 and nums[i + 2] - nums[i + 1] == d) else 1
                    
                    ans = max(ans, l_len + 1 + r_len)
                    
        return ans
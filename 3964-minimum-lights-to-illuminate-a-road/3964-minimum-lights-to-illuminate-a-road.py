from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # 1. Record illumination intervals using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        # Build visibility status via prefix sum
        visible = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                visible[i] = True
                
        # 2. Greedily cover uncovered positions
        added = 0
        i = 0
        while i < n:
            if not visible[i]:
                added += 1
                i += 3
            else:
                i += 1
                
        return added
from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        result = []
        
        for r1 in range(m):
            for c1 in range(n):
                # Check if (r1, c1) is the top-left corner of a new farmland group
                if land[r1][c1] == 1 and (r1 == 0 or land[r1 - 1][c1] == 0) and (c1 == 0 or land[r1][c1 - 1] == 0):
                    r2, c2 = r1, c1
                    
                    # Expand downwards to find the bottom boundary
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1
                    
                    # Expand rightwards to find the right boundary
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1
                        
                    result.append([r1, c1, r2, c2])
                    
        return result
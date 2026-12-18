from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        # Prefix sums for nums and cost
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        
        # dp[r]: minimum cost to divide nums[0..r-1] (including future +k penalties)
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            p_r = pref_nums[r]
            c_r = pref_cost[r]
            for l in range(r):
                subarray_cost = p_r * (c_r - pref_cost[l])
                k_penalty = k * (total_cost - pref_cost[l])
                dp[r] = min(dp[r], dp[l] + subarray_cost + k_penalty)
                
        return dp[n]
from typing import List

class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        state = [False] * 101
        
        for b in bulbs:
            state[b] = not state[b]
            
        return [i for i in range(1, 101) if state[i]]

# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.toggleLightBulbs([10, 30, 20, 10]))  # Output: [20, 30]
    print(sol.toggleLightBulbs([100, 100]))        # Output: []
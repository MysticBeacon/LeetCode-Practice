from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # 1. Count the frequency of each character
        freqs = sorted(Counter(s).values())
        
        # 2. If distinct characters are already at most k, no deletions needed
        if len(freqs) <= k:
            return 0
            
        # 3. Delete all occurrences of the (len(freqs) - k) least frequent characters
        return sum(freqs[:len(freqs) - k])
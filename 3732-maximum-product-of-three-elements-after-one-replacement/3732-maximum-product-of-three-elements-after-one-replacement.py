
class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        # Find the two largest absolute values
        nums.sort(key=abs, reverse=True)

        # Replace a third element with 100000 or -100000
        return abs(nums[0]) * abs(nums[1]) * 100000

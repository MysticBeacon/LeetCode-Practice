
class Solution:
    def arrayChange(self, nums, operations):
        pos = {}

        # Store the index of each number
        for i in range(len(nums)):
            pos[nums[i]] = i

        # Perform all replacement operations
        for old, new in operations:
            idx = pos[old]

            # Replace the old number
            nums[idx] = new

            # Update the dictionary
            del pos[old]
            pos[new] = idx

        return nums

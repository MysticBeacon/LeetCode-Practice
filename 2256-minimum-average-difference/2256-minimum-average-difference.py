class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)

        total_sum = sum(nums)
        left_sum = 0

        min_diff = float('inf')
        result = 0

        for i in range(n):

            # Add current element to left sum
            left_sum += nums[i]

            # Calculate left average
            left_avg = left_sum // (i + 1)

            # Calculate right average
            right_count = n - i - 1

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total_sum - left_sum) // right_count

            # Calculate absolute average difference
            diff = abs(left_avg - right_avg)

            # Update minimum difference
            if diff < min_diff:
                min_diff = diff
                result = i

        return result
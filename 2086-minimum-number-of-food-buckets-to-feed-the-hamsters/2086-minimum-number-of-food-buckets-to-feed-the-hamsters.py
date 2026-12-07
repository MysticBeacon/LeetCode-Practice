
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        buckets = list(hamsters)
        count = 0

        for i in range(len(buckets)):

            if buckets[i] == 'H':

                # Already has a bucket on the left
                if i > 0 and buckets[i - 1] == 'B':
                    continue

                # Try placing a bucket on the right
                if i + 1 < len(buckets) and buckets[i + 1] == '.':
                    buckets[i + 1] = 'B'
                    count += 1

                # Otherwise, try placing a bucket on the left
                elif i > 0 and buckets[i - 1] == '.':
                    buckets[i - 1] = 'B'
                    count += 1

                # No available position
                else:
                    return -1

        return count

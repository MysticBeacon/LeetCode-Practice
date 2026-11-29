
class Solution:
    def friendRequests(self, n, restrictions, requests):

        # Initialize DSU
        parent = list(range(n))

        # Find with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        # Process each friend request
        for u, v in requests:

            pu = find(u)
            pv = find(v)

            # Already in the same group
            if pu == pv:
                result.append(True)
                continue

            # Check all restrictions
            possible = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                # Merging pu and pv would violate restriction
                if (pu == px and pv == py) or (pu == py and pv == px):
                    possible = False
                    break

            if possible:
                # Merge the two groups
                parent[pu] = pv
                result.append(True)
            else:
                result.append(False)

        return result

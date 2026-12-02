
class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)

        parent = list(range(n))
        rank = [0] * n

        # Find with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Union by rank
        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                parent[rootX] = rootY
            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX
            else:
                parent[rootY] = rootX
                rank[rootX] += 1

        # Connect all swappable indices
        for a, b in pairs:
            union(a, b)

        # Group indices by connected component
        from collections import defaultdict

        groups = defaultdict(list)

        for i in range(n):
            root = find(i)
            groups[root].append(i)

        # Build the lexicographically smallest string
        result = list(s)

        for indices in groups.values():
            chars = sorted(result[i] for i in indices)
            indices.sort()

            for i, ch in zip(indices, chars):
                result[i] = ch

        return ''.join(result)

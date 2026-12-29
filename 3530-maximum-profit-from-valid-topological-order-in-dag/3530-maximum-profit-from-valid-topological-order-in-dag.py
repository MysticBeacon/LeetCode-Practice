from collections import defaultdict
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Fast path when there are no dependency constraints
        if not edges:
            return sum(s * i for i, s in enumerate(sorted(score), 1))

        in_mask = [0] * n
        out_mask = [0] * n
        for u, v in edges:
            in_mask[v] |= 1 << u
            out_mask[u] |= 1 << v

        # Chain interchangeable nodes (same prerequisites and dependents) in ascending score order
        groups = defaultdict(list)
        for i in range(n):
            groups[(in_mask[i], out_mask[i])].append(i)

        for nodes in groups.values():
            if len(nodes) > 1:
                nodes.sort(key=score.__getitem__)
                for a, b in zip(nodes, nodes[1:]):
                    in_mask[b] |= 1 << a
                    out_mask[a] |= 1 << b

        non_sinks = []
        sinks = []
        non_sink_mask = 0

        for i in range(n):
            bit = 1 << i
            if out_mask[i]:
                non_sinks.append((bit, in_mask[i], score[i]))
                non_sink_mask |= bit
            else:
                sinks.append((score[i], bit, in_mask[i]))

        sinks.sort()  # Ascending order by score

        # Layer-by-layer bitmask DP: dp[mask] = max profit for placing the nodes in mask
        dp = {0: 0}
        ans = 0

        for pos in range(1, n + 1):
            ndp = {}
            for mask, val in dp.items():
                # Once all non-sinks are placed, remaining sinks can be placed in ascending score order
                if (mask & non_sink_mask) == non_sink_mask:
                    total = val
                    p = pos
                    for sc, bit, _ in sinks:
                        if not (mask & bit):
                            total += sc * p
                            p += 1
                    if total > ans:
                        ans = total
                    continue

                # Option 1: place any unlocked non-sink
                for bit, req, sc in non_sinks:
                    if not (mask & bit) and (mask & req) == req:
                        nmask = mask | bit
                        nval = val + sc * pos
                        if nval > ndp.get(nmask, -1):
                            ndp[nmask] = nval

                # Option 2: among unlocked sinks, only branch on the lowest-score one
                for sc, bit, req in sinks:
                    if not (mask & bit) and (mask & req) == req:
                        nmask = mask | bit
                        nval = val + sc * pos
                        if nval > ndp.get(nmask, -1):
                            ndp[nmask] = nval
                        break

            dp = ndp
            if not dp:
                break

        return ans
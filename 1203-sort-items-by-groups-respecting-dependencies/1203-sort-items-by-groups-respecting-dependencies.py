
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create adjacency lists
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build both graphs
        for i in range(n):
            for prev in beforeItems[i]:

                # Item-level dependency
                itemGraph[prev].append(i)
                itemIndegree[i] += 1

                # Group-level dependency
                if group[prev] != group[i]:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort for items
        def topoSort(graph, indegree, size):
            queue = deque()

            for i in range(size):
                if indegree[i] == 0:
                    queue.append(i)

            order = []

            while queue:
                node = queue.popleft()
                order.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(order) == size:
                return order

            return []

        # Sort groups topologically
        groupOrder = topoSort(
            groupGraph, groupIndegree, m
        )

        if not groupOrder:
            return []

        # Sort all items topologically
        itemOrder = topoSort(
            itemGraph, itemIndegree, n
        )

        if not itemOrder:
            return []

        # Group items according to their group
        groupedItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupedItems[group[item]].append(item)

        # Construct final answer using group order
        result = []

        for g in groupOrder:
            result.extend(groupedItems[g])

        return result

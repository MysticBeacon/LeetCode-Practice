
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        # Build mapping graph
        graph = {}

        for old, new in mappings:
            if old not in graph:
                graph[old] = set()

            graph[old].add(new)

        m = len(sub)
        n = len(s)

        # Check every possible substring
        for i in range(n - m + 1):

            possible = True

            for j in range(m):

                original = sub[j]
                target = s[i + j]

                # Characters already match
                if original == target:
                    continue

                # Check if direct replacement is allowed
                if target not in graph.get(original, set()):
                    possible = False
                    break

            if possible:
                return True

        return False

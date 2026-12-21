from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def possible_sums(digits: str):
            sums = set()
            length = len(digits)

            def collect(idx: int, total: int) -> None:
                if idx == length:
                    sums.add(total)
                    return
                num = 0
                for k in range(idx, length):
                    num = num * 10 + int(digits[k])
                    collect(k + 1, total + num)

            collect(0, 0)
            return tuple(sorted(sums))

        def tokenize(s: str):
            tokens = []
            i = 0
            n = len(s)
            while i < n:
                if s[i].isdigit():
                    j = i
                    while j < n and s[j].isdigit():
                        j += 1
                    tokens.append(possible_sums(s[i:j]))
                    i = j
                else:
                    tokens.append(s[i])
                    i += 1
            return tokens

        def build_bounds(tokens):
            n = len(tokens)
            min_len = [0] * (n + 1)
            max_len = [0] * (n + 1)
            for i in range(n - 1, -1, -1):
                tok = tokens[i]
                if isinstance(tok, str):
                    min_len[i] = min_len[i + 1] + 1
                    max_len[i] = max_len[i + 1] + 1
                else:
                    min_len[i] = min_len[i + 1] + tok[0]
                    max_len[i] = max_len[i + 1] + tok[-1]
            return min_len, max_len

        t1, t2 = tokenize(s1), tokenize(s2)
        n1, n2 = len(t1), len(t2)
        min1, max1 = build_bounds(t1)
        min2, max2 = build_bounds(t2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Remaining length in s2 minus remaining length in s1 must equal diff
            if diff < min2[j] - max1[i] or diff > max2[j] - min1[i]:
                return False

            if diff == 0:
                if isinstance(t1[i], tuple):
                    return any(dfs(i + 1, j, val) for val in t1[i])
                if isinstance(t2[j], tuple):
                    return any(dfs(i, j + 1, -val) for val in t2[j])
                return t1[i] == t2[j] and dfs(i + 1, j + 1, 0)

            if diff > 0:
                if isinstance(t2[j], str):
                    return dfs(i, j + 1, diff - 1)
                return any(dfs(i, j + 1, diff - val) for val in t2[j])

            # diff < 0
            if isinstance(t1[i], str):
                return dfs(i + 1, j, diff + 1)
            return any(dfs(i + 1, j, diff + val) for val in t1[i])

        return dfs(0, 0, 0)
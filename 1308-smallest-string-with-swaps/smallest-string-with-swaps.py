class Solution:

    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adj: list[list[int]] = [[] for _ in range(n)]
        for a, b in pairs:
            adj[a].append(b)
            adj[b].append(a)

        visited = [False] * n
        res = [""] * n

        for start in range(n):
            if visited[start]:
                continue

            # Iterative DFS to gather all indices and characters in this component
            stack = [start]
            visited[start] = True
            comp_indices: list[int] = []
            comp_chars: list[str] = []

            while stack:
                node = stack.pop()
                comp_indices.append(node)
                comp_chars.append(s[node])

                for nxt in adj[node]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)

            comp_indices.sort()
            comp_chars.sort()

            for idx, ch in zip(comp_indices, comp_chars):
                res[idx] = ch

        return "".join(res)
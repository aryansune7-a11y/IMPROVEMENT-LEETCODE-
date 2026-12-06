class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = {}
        indegree = {}
        outdegree = {}

        for u, v in pairs:
            graph.setdefault(u, []).append(v)

            outdegree[u] = outdegree.get(u, 0) + 1
            indegree[v] = indegree.get(v, 0) + 1

        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree.get(node, 0) == 1:
                start = node
                break

        ans = []

        def dfs(node):
            while graph.get(node):
                next_node = graph[node].pop()
                dfs(next_node)

            ans.append(node)

        dfs(start)
        ans.reverse()

        result = []

        for i in range(len(ans) - 1):
            result.append([ans[i], ans[i + 1]])

        return result
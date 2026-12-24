def dfs_recursion(visited, adj_list, node, ans_list):
    if not visited[node]:
        ans_list.append(node)
        visited[node] = 1
        for val in adj_list[node]:
            dfs_recursion(visited, adj_list, val, ans_list)


def dfs(adj):
    adj_list = {}
    for i in range(len(adj)):
        adj_list[i] = adj[i]

    visited = [0] * len(adj)
    ans_list = []

    starting_node = 0
    dfs_recursion(visited, adj_list, starting_node, ans_list)
    return ans_list


# print(bfs([[2, 3, 1], [0], [0, 4], [0], [2]]))
# print(bfs([[1, 2], [0, 2], [0, 1, 3, 4], [2], [2]]))

print(dfs([[2, 3, 1], [0], [0, 4], [0], [2]]))
print(dfs([[1, 2], [0, 2], [0, 1, 3, 4], [2], [2]]))

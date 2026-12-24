def dfs_iterative(adj: list[list[int]]) -> list[int]:
    # code here
    adj_list = {}
    ans = []
    visited = [0] * len(adj)
    for i in range(len(adj)):
        adj_list[i] = adj[i]

    stack = [0]
    visited[0] = 1

    while stack:
        first_val = stack.pop()
        visited[first_val] = 1
        # print(first_val)
        if first_val not in ans:
            ans.append(first_val)
        xx = adj_list[first_val]
        xx.reverse()
        for val in xx:
            # print(val, visited[val])
            if visited[val] != 1:
                visited[val] = 1
                stack.append(val)

        # print(qq, "--->", visited)
    print(ans)


# dfs_iterative([[2, 3, 1], [0], [0, 4], [0], [2]])
# dfs_iterative([[1, 2], [0, 2], [0, 1, 3, 4], [2], [2]])
def dfs(node, adj_list, visited, ans_list):
    visited[node] = 1
    ans_list.append(node)
    for val in adj_list[node]:
        if not visited[val]:
            dfs(val, adj_list, visited, ans_list)


def dfs_recursion(adj: list[list[int]]) -> list[int]:
    adj_list = {}
    for i in range(len(adj)):
        adj_list[i] = adj[i]
    # print(adj_list)
    visited = [0] * len(adj)
    ans_list = []
    start_node = 0
    dfs(start_node, adj_list, visited, ans_list)
    return ans_list


# print(dfs_recursion([[2, 3, 1], [0], [0, 4], [0], [2]]))
print(dfs_recursion([[1, 2], [0, 2], [0, 1, 3, 4], [2], [2]]))

def bfs(adj: list[list[int]]) -> list[int]:
    # code here
    adj_list = {}
    ans = []
    visited = [0] * len(adj)
    for i in range(len(adj)):
        adj_list[i] = adj[i]

    qq = [0]
    visited[0] = 1

    while len(qq) != 0:
        first_val = qq.pop(0)
        # print(first_val)
        ans.append(first_val)
        for val in adj_list[first_val]:
            # print(val, visited[val])
            if visited[val] != 1:
                qq.append(val)
                visited[val] = 1

        # print(qq, "--->", visited)
    print(ans)


# bfs([[2, 3, 1], [0], [0, 4], [0], [2]])
bfs([[1, 2], [0, 2], [0, 1, 3, 4], [2], [2]])

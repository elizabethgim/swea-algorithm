import sys
from collections import deque

sys.stdin = open("input.txt", "r")

T = 10
def bfs(network, start):
    queue = deque()
    queue.append((start, 0))

    visited = []
    visited.append(start)
    leaf = {}
    while queue:
        node, stage = queue.popleft()

        if stage not in leaf:
            leaf[stage] = []

        leaf[stage].append(node)

        if node in network.keys():
            for nn in network[node]:
                if nn not in visited:
                    visited.append(nn)
                    queue.append((nn, stage + 1))

    return max(leaf[max(leaf)])

for tc in range(1, T+1):
    N, S = map(int, input().split())
    arr = list(map(int, input().split()))
    network = {}

    for i in range(N):
        if i % 2 == 0:
            if arr[i] not in network:
                network[arr[i]] = []
            network[arr[i]].append(arr[i+1])

    print(f"#{tc} {bfs(network, S)}")
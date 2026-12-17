import sys

sys.stdin = open("input.txt", "r")

T = int(input())

for tc in range(1, T+1):
    N, K = map(int, input().split())

    volume = [0 for _ in range(N+1)]
    cost = [0 for _ in range(N+1)]

    for i in range(N):
        v, c = map(int, input().split())
        volume[i+1] = v
        cost[i+1] = c

    dp = [[0 for _ in range(K+1)] for _ in range(N+1)]

    for i in range(1, N+1):
        for j in range(1, K+1):
            dp[i][j] = dp[i-1][j]
            if volume[i] <= j:
                dp[i][j] = max(dp[i][j], dp[i-1][j-volume[i]] + cost[i])

    for i in range(N):
        print(dp[i])

    print(f"#{tc} {dp[N][K]}")

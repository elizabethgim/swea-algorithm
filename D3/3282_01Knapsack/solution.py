import sys
sys.stdin = open('input.txt')

T = int(input())

for tc in range(1, T + 1):
    N, K = map(int, input().split())

    dp = [[0 for _ in range(K + 1)] for _ in range(N + 1)]

    volume = [0] * (N+1)
    cost = [0] * (N+1)

    for i in range(N):
        v, c = map(int, input().split())
        volume[i+1] = v
        cost[i+1] = c

    for i in range(1, N + 1):
        for j in range(1, K + 1):
            if j < volume[i]:
                dp[i][j] = dp[i-1][j]
            else:
                dp[i][j] = max(dp[i-1][j-volume[i]]+ cost[i], dp[i-1][j])

    print(f"#{tc} {dp[N][K]}")

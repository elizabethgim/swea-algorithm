'''
N: 재료의 수
L: 제한 칼로리

'''
import sys
sys.stdin = open('input.txt')

T = int(input())

for tc in range(1, T+1):
    N, L = map(int, input().split())

    calories = [0 for _ in range(N+1)]
    scores = [0 for _ in range(N+1)]

    for i in range(1, N+1):
        s, c = map(int, input().split())
        scores[i] = s
        calories[i] = c

    dp = [[0 for _ in range(L+1)] for _ in range(N+1)]

    for i in range(1, N+1):
        for j in range(1, L+1):
            dp[i][j] = dp[i-1][j]
            if calories[i] <= j:
                dp[i][j] = max(dp[i-1][j-calories[i]]+scores[i], dp[i-1][j])

    print(f"#{tc} {dp[N][L]}")

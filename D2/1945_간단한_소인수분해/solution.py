import sys
sys.stdin = open('input.txt')

T = int(input())

for tc in range(1, T+1):
    N = int(input())

    # 2, 3, 5, 7, 11
    numbers = [0, 0, 0, 0, 0]

    while N >= 0:
        flag = False

        if N % 2 == 0:
            N = N // 2
            numbers[0] += 1
            flag = True
        if N % 3 == 0:
            N = N // 3
            numbers[1] += 1
            flag = True
        if N % 5 == 0:
            N = N // 5
            numbers[2] += 1
            flag = True
        if N % 7 == 0:
            N = N // 7
            numbers[3] += 1
            flag = True
        if N % 11 == 0:
            N = N // 11
            numbers[4] += 1
            flag = True

        if not flag:
            break

    print(f"#{tc}", end=" ")
    for num in numbers:
        print(num, end=" ")
    print()

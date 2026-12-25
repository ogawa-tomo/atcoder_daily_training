from itertools import product


N, K, X = map(int, input().split())

S: list[str] = []
for _ in range(N):
    s = input()
    S.append(s)

patterns = product(S, repeat=K)
strings = ["".join(pattern) for pattern in patterns]
strings.sort()
print(strings[X - 1])

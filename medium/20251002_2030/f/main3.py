import sys
from typing import TypeVar

# 再帰呼び出しの深さの上限を深くする
sys.setrecursionlimit(10**9)  # 10^9が限界らしく、10^10にするとREになっちゃった

T = TypeVar("T")


def get_all_patterns(all_set: list[T], length: int):
    class DFS:
        def __init__(self, length: int, all_set: list[T]) -> None:
            self.length = length
            self.patterns: list[list[T]] = []
            self.all_set = all_set

        def dfs(self, current: list[T], count: int):
            if count == self.length:
                self.patterns.append(current)
                return

            for n in self.all_set:
                next_current = current.copy()
                next_current.append(n)
                self.dfs(next_current, count + 1)

    dfs = DFS(length, all_set)
    dfs.dfs([], 0)
    return dfs.patterns


N, K, X = map(int, input().split())

S: list[str] = []
for _ in range(N):
    s = input()
    S.append(s)

patterns = get_all_patterns(S, K)
strings = ["".join(pattern) for pattern in patterns]
strings.sort()
print(strings[X - 1])

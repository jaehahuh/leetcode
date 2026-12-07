class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        hamsters = list(hamsters)
        n = len(hamsters)
        buckets = 0

        for i in range(n):
            if hamsters[i] != 'H':
                continue

            # 왼쪽에 먹이통이 있으면 해결
            if i > 0 and hamsters[i - 1] == 'B':
                continue

            # 오른쪽에 빈 공간이 있으면 설치
            if i + 1 < n and hamsters[i + 1] == '.':
                hamsters[i + 1] = 'B'
                buckets += 1
                continue

            # 왼쪽에 빈 공간이 있으면 설치
            if i > 0 and hamsters[i - 1] == '.':
                hamsters[i - 1] = 'B'
                buckets += 1
                continue

            return -1

        return buckets
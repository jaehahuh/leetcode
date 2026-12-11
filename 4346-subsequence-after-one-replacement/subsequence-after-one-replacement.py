class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)

        matched_without_replacement = 0
        matched_with_replacement = 0

        for ch in t:
            # 교체를 최대 한 번 허용한 상태에서 정상 매칭
            if (matched_with_replacement < n and
                s[matched_with_replacement] == ch):
                matched_with_replacement += 1

            # 교체 기회를 사용하는 경우
            matched_with_replacement = max(
                matched_with_replacement,
                matched_without_replacement + 1
            )

            # 교체 없이 정상적으로 매칭 가능한 상태 
            if (matched_without_replacement < n and
                s[matched_without_replacement] == ch):
                matched_without_replacement += 1

            if matched_with_replacement == n:
                return True

        return False
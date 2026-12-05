class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Dp top down
        m = len(text1)
        n = len(text2)
        cache = [[-1] * (n+1) for _ in range(m+1)]

        def lcs(m,n):
            if m == 0 or n == 0:
                return 0
            if cache[m][n] != -1:
                return cache[m][n]
            if text1[m-1] == text2[n-1]:
                cache[m][n] = 1 + lcs(m-1,n-1)
            else:
                cache[m][n] = max(lcs(m,n-1), lcs(m-1,n))
            return cache[m][n]
        return lcs(m,n)

        # Time complexity - O(m*n)
        # Space complexity - O(m*n)
        
class Solution:
    def scoreOfString(self, s: str) -> int:
        left = 0
        currentSum = 0
        for right in range(1,len(s)):
            currentSum += abs(ord(s[right]) - ord(s[left]))
            left += 1
        return currentSum
        
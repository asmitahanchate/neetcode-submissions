class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # For duplicates try and use a set
        window = set()
        left, length = 0, 0

        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[left])
                left += 1
            window.add(s[right])
            length = max(length, right - left + 1)
        return length

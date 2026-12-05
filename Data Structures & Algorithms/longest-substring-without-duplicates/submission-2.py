class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # First thing when you see without duplicate, think of a set
        window = set()
        length,left = 0,0

        for right in range(len(s)):
            while s[right] in window:
                window.remove(s[left])
                left += 1
            window.add(s[right])
            length = max(length,right-left+1)
        return length


from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq,freq1 = {}, {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        for char1 in t:
            freq1[char1] = freq1.get(char1, 0) + 1
        return (freq == freq1)

        
from collections import Counter
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = Counter(s)
        sorted_freq = sorted(freq.items(), key = lambda item:item[1], reverse = True)

        count = {}
        result = 0

        left = 0
        for right in range(len(s)):
            count[s[right]] = 1 + count.get(s[right], 0)
            while (right-left+1) - max(count.values()) > k:
                count[s[left]] -=1
                left += 1
            result = max(result, right-left+1)
        print(count) # Same as freq map but this has to be manipulated
        return result

            
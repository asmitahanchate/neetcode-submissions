class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        left, length, minLength = 0, 0, float("inf")
        count = len(t)          # CHANGED: count = how many chars of t are still missing
        start = 0               # ADDED: where the best window starts (to return it)

        for right in range(len(s)):
            if need[s[right]] > 0:      # CHANGED: this char was still needed
                count -= 1
            need[s[right]] -= 1         # CHANGED: decrement for EVERY char (extras go negative)

            while count == 0:           # CHANGED: shrink while the window has everything
                length = right - left + 1
                if length < minLength:  # ADDED: remember where the best window starts
                    minLength = length
                    start = left
                need[s[left]] += 1      # give s[left] back
                if need[s[left]] > 0:   # we just gave away a char we needed
                    count += 1
                left += 1               # CHANGED: always move left (it was inside the if)
        return "" if minLength == float("inf") else s[start:start + minLength]   # CHANGED: return the substring
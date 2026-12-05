class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)

        # SOrting takes O (nlogn) because python uses Tim Sort
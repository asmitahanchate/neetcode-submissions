class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        freq = Counter(magazine)
        # .remove is a bad idea 

        ransomNote = list(ransomNote)
        result = []

        for idx in range(len(ransomNote)):
            if ransomNote[idx] in freq and freq[ransomNote[idx]] > 0:
                freq[ransomNote[idx]] -= 1
                result.append(ransomNote[idx])
        return True if result == ransomNote else False

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Maybe go for freq. Order matters so can't do freq
        # freq_s1 = Counter(s1)
        # freq_s2 = Counter(s2)
        # count = 0
        # print(freq_s1)
        # print(freq_s2)
        # for key, val in freq_s2.items():
        #     if key in freq_s1 and freq_s2[key] <= freq_s1[key]:
        #         count += 1
        #         freq_s1[key] -= 1
        # for val in freq_s1.values():
        #     if val > 0:
        #         return False
        #     else:
        #         return True

        # Sliding window
        if len(s1) > len(s2):
            return False
        matches = 0
        s1Count, s2Count = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1
        for i in range(26):
            matches += 1 if s1Count[i] == s2Count[i] else 0
        left = 0
        for right in range(len(s1), len(s2)):
            if matches == 26:
                return True
            index = ord(s2[right]) - ord('a')
            s2Count[index] += 1
            if s2Count[index] == s1Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                matches -= 1

            # For left 
            index = ord(s2[left]) - ord('a')
            s2Count[index] -= 1
            if s2Count[index] == s1Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1
            left += 1
        return matches == 26

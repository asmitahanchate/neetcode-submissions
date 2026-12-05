class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ""
        # Order is important, cannot use freq
        # Arbitarily choose first string
        for idx in range(len(strs[0])):
            # Now compare each string
            for s in strs:
                if idx == len(s) or s[idx] != strs[0][idx]:
                    return result
            result += strs[0][idx]
        return result

        # Time complexity - O(n*m) where n is the number of strings and 
        # m is the longest string in the array
        

            
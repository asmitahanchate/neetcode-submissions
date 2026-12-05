class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result
    def decode(self, s: str) -> List[str]:
        # 4#neet4#code4#love3#you input
        result = []
        i = 0
        while i < len(s):
            len_of_word = ""
            while s[i] != "#":
                len_of_word += s[i]
                i += 1
            i += 1
            length = int(len_of_word)
            word = s[i : i+ length]
            result.append(word)
            i += length
        return result
        # Time complexity - O(n*len(str)) for both encode and decode
            
        


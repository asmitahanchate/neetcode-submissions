class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # My logic 
        freq = {}
        for word in strs:
            key = "".join(sorted(word)) #Sorting each word is nlogn
            if key in freq:
                freq[key].append(word) # Checking is O(n)
            else:
                freq[key] = [word]
        return list(freq.values())
        # Time complexity - O(n) + O(nlogn) which is bad

        # # Better solution
        # result = defaultdict(list)
        # for s in strs:
        #     count = [0] * 26
        #     # for each char
        #     for c in s:
        #         count[ord(c) - ord("a")] += 1
        #     result[tuple(count)].append(s)
        # return list(result.values())
        # # Time complexity - O(m * n )


        


        
from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        master = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in master:
                master[key] = []
            master[key].append(s)
        return list(master.values())

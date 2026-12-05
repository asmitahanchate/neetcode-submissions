from collections import defaultdict
# defaultdict is very useful for grouping items
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Now with the original throught of sorting
        result = defaultdict(list)
        for s in strs:
            sorted_str = ''.join(sorted(s))
            result[sorted_str].append(s) # This means [['a','c','t']:['act','cat], so on]
        return list(result.values())

        #Time complexity - O(m(num of strings) * nlogn(python's sorting algo complecity for each str))
        # Space complexity O(m*n)

       
        

        
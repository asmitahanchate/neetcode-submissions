import heapq
from collections import Counter
from collections import defaultdict
from itertools import islice

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        res = Counter(nums)
        res = dict(sorted(res.items(), key =lambda item:item[1], reverse= True))
        return list(islice(res.keys(), k))




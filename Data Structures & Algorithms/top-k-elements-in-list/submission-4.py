import heapq
from collections import Counter
from collections import defaultdict
from itertools import islice

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # res = arr = []
        # if len(nums) == k: return nums

        # hm = Counter(nums)
        # for key in hm:
        #     hm[key] *= -1

        # list_= list(hm.values())
        
        # heapq.heapify(list_)
        
        # while k > 0:
        #     res = heapq.heappop(list_)
        #     print(res)
        #     k -= 1
        #     for key, val in hm.items():
        #         if val == res:
        #             arr.append(key)
        #             hm.pop(key)
        #             break
        # return arr

        res = Counter(nums)
        res = dict(sorted(res.items(), key =lambda item:item[1], reverse= True))
        return list(islice(res.keys(), k))




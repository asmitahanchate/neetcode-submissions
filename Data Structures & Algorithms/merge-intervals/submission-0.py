class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i:i[0]) 
        output = [intervals[0]] # Last merged interval which is first in our list
        # Time compleoixty - O(nlogn)
        for i in range(1,len(intervals)):
            i1 = output[-1]
            i2 = intervals[i]
            if i2[0] <= i1[1]:
                i1[1] = max(i1[1], i2[1])
            else:
                output.append(i2)
        return output



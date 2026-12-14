"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # startTimes = sorted([i.start for i in intervals])
        # endTimes = sorted([i.end for i in intervals])

        # res, count = 0,0
        # start, end = 0,0

        # while start < len(intervals):
        #     if startTimes[start] < endTimes[end]:
        #         start += 1
        #         count += 1
        #     else:
        #         end += 1
        #         count -= 1
        #     res = max(res,count)
        # return res
        # Time complexity - O(nlogn)

        # What if you have meeting rooms logic but instead of when it overlap, you increment count?
        intervals.sort(key= lambda i:i.start)
        rooms = []
        for meetings in intervals:
            if rooms and rooms[0] <= meetings.start:
                heapq.heappop(rooms)
            heapq.heappush(rooms, meetings.end)
        return len(rooms)

        
            
        
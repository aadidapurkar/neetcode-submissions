"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        parsedIntervals = []
        for iv in intervals:
            parsedIntervals.append((iv.start, iv.end))
        parsedIntervals.sort(key=self.intKey)
        print(parsedIntervals)

        if len(parsedIntervals) <= 1:
            return True

        for i in range(len(parsedIntervals)-1):
            if parsedIntervals[i][1] <= parsedIntervals[i+1][0]:
                pass
            else:
                return False
        return True
    def intKey(self, tup):
        return tup[0]
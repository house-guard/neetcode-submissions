"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        s = []
        e = []
        now = 0

        for i, inter in enumerate(intervals):
            s.append((inter.start,i))
            e.append((inter.end,i))
        
        s = sorted(s)
        e = sorted(e)
        for i in range(len(s)):
            st = s[i][0]
            st_idx = s[i][1]
            en = e[i][0]
            en_idx = e[i][1]

            if(now>st):
                return False
            now = en
            if(st_idx != en_idx or st >= en):
                return False
        
        return True

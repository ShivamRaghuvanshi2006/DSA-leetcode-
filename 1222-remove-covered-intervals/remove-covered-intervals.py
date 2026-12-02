class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))
        count = 0
        max_end = -1
        for _, e in intervals:
            if e > max_end:
                count += 1
                max_end = e
        return count

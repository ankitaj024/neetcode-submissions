class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        for i in range(len(intervals)):
            curr_start , curr_end = intervals[i][0], intervals[i][1]
            new_start, new_end = newInterval[0], newInterval[1]

            if new_end < curr_start:
                res.append(newInterval)

                return res + intervals[i:]

            elif new_start>curr_end:
                res.append(intervals[i])

            else:
                newInterval = [
                    min(new_start, curr_start),
                    max(new_end, curr_end)
                ]

        res.append(newInterval)
        return res
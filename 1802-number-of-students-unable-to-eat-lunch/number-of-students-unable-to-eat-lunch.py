from collections import Counter
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        c=Counter(students)
        for s in sandwiches:
            if c[s]==0: break
            c[s]-=1
        return sum(c.values())

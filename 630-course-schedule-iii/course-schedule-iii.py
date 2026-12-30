import heapq
class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses.sort(key=lambda x:x[1])
        heap=[]; total=0
        for dur,dead in courses:
            total+=dur; heapq.heappush(heap,-dur)
            if total>dead:
                total+=heapq.heappop(heap)
        return len(heap)

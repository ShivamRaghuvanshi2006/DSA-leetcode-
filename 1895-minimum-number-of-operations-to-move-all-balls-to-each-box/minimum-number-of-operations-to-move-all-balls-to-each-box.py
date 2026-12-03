class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        ones = [i for i, c in enumerate(boxes) if c == '1']
        return [sum(abs(i - j) for j in ones) for i in range(len(boxes))]
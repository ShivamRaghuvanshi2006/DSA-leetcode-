class Solution:
    def arrayRankTransform(self, arr: list[int]) -> list[int]:
        s=sorted(set(arr))
        m={v:i+1 for i,v in enumerate(s)}
        return [m[x] for x in arr]

class Solution:
    def arrayRankTransform(self, arr):
        s=sorted(set(arr))
        m={v:i+1 for i,v in enumerate(s)}
        return [m[x] for x in arr]

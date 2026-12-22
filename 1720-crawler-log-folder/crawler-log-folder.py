class Solution:
    def minOperations(self, logs: list[str]) -> int:
        d=0
        for x in logs:
            if x=='../': d=max(0,d-1)
            elif x=='./': pass
            else: d+=1
        return d

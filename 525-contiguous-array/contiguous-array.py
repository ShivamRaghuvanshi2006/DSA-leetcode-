class Solution:
    def findMaxLength(self, nums) -> int:
        d={0:-1}
        bal=0
        best=0
        for i,v in enumerate(nums):
            bal+= 1 if v==1 else -1
            if bal in d:
                best=max(best,i-d[bal])
            else:
                d[bal]=i
        return best

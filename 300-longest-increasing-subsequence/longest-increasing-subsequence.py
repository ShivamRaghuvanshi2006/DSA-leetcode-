class Solution:
    def lengthOfLIS(self, nums):
        import bisect
        d=[]
        for x in nums:
            i=bisect.bisect_left(d,x)
            if i==len(d):
                d.append(x)
            else:
                d[i]=x
        return len(d)

class Solution:
    def splitArray(self, nums: list[int]) -> int:
        n=len(nums); is_p=[True]*n
        if n>0: is_p[0]=False
        if n>1: is_p[1]=False
        i=2
        while i*i<n:
            if is_p[i]:
                for j in range(i*i,n,i): is_p[j]=False
            i+=1
        a=sum(x for i,x in enumerate(nums) if is_p[i]); b=sum(nums)-a
        return abs(a-b)

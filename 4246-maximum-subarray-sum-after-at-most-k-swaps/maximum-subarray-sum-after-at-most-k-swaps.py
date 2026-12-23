from bisect import insort,bisect_left
class Solution:
    def maxSum(self, nums: list[int], k: int) -> int:
        n=len(nums)
        if k==0:
            best=cur=nums[0]
            for x in nums[1:]: cur=x if cur<0 else cur+x; best=max(best,cur)
            return best
        pos=sum(1 for x in nums if x>0); UB=sum(x for x in nums if x>0)
        if pos==0: return max(nums)
        if k>=pos: return UB
        ans=nums[0]; allsorted=sorted(nums)
        for l in range(n):
            outside=allsorted[:]; inside=[]; sub=0
            for r in range(l,n):
                x=nums[r]; insort(inside,x); del outside[bisect_left(outside,x)]; sub+=x
                lim=k; li=len(inside); lo_=len(outside)
                if li<lim: lim=li
                if lo_<lim: lim=lo_
                t=0
                if lim:
                    lo=0; hi=lim
                    while lo<hi:
                        mid=(lo+hi+1)//2
                        if outside[-mid]>inside[mid-1]: lo=mid
                        else: hi=mid-1
                    t=lo
                gain=(sum(outside[-t:])-sum(inside[:t])) if t else 0
                val=sub+gain
                if val>ans:
                    ans=val
                    if ans==UB: return ans
        return ans

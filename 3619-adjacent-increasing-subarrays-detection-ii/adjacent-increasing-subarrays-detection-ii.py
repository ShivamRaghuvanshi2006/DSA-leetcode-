class Solution:
    def maxIncreasingSubarrays(self, nums: List[int]) -> int:
        n=len(nums)
        inc=[1]*n
        for i in range(1,n):
            inc[i]=inc[i-1]+1 if nums[i]>nums[i-1] else 1
        def ok(k):
            for a in range(n-2*k+1):
                if inc[a+k-1]>=k and inc[a+2*k-1]>=k: return True
            return False
        lo,hi=1,n//2
        while lo<=hi:
            mid=(lo+hi)//2
            if ok(mid):
                ans=mid; lo=mid+1
            else:
                hi=mid-1
        return ans

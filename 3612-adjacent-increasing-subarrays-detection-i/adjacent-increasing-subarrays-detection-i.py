class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        n=len(nums); streak=1
        inc=[1]*n
        for i in range(1,n):
            streak = streak+1 if nums[i]>nums[i-1] else 1
            inc[i]=streak
        for a in range(n-2*k+1):
            if inc[a+k-1]>=k and inc[a+2*k-1]>=k: return True
        return False

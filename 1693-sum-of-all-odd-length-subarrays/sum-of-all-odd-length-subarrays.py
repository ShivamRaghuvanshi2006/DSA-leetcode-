class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n=len(arr); ans=0
        for i,x in enumerate(arr):
            left=i+1; right=n-i
            cnt=((left+1)//2)*((right+1)//2) if left%2==0 or right%2==0 else ((left*right+1)//2)
            # simpler brute contribution check via counts of odd lengths containing i
            cnt=0
            for L in range(1,n+1,2):
                lo=max(0,i-L+1); hi=min(i,n-L)
                if hi>=lo: cnt+=hi-lo+1
            ans+=x*cnt
        return ans

class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        lo,hi=1,m*n
        while lo<hi:
            mid=(lo+hi)//2
            cnt=sum(min(n,mid//i) for i in range(1,m+1))
            if cnt>=k: hi=mid
            else: lo=mid+1
        return lo

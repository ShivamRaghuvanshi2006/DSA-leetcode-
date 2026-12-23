class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        cur=1; k-=1
        def steps(prefix):
            s=0; first=prefix; last=prefix
            while first<=n:
                s+=min(last,n)-first+1; first*=10; last=last*10+9
            return s
        while k:
            st=steps(cur)
            if st<=k:
                cur+=1; k-=st
            else:
                cur*=10; k-=1
        return cur

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        n=len(matrix); lo,hi=matrix[0][0],matrix[-1][-1]
        while lo<hi:
            mid=(lo+hi)//2; cnt=0; r=n-1
            for i in range(n):
                while r>=0 and matrix[i][r]>mid: r-=1
                cnt+=r+1
            if cnt>=k: hi=mid
            else: lo=mid+1
        return lo

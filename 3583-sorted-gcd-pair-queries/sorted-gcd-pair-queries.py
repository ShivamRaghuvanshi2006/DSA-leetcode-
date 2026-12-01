class Solution:
    def gcdValues(self, nums, queries):
        maxV=max(nums)
        freq=[0]*(maxV+1)
        for v in nums:
            freq[v]+=1
        cnt=[0]*(maxV+1)
        for d in range(1,maxV+1):
            s=0
            for m in range(d,maxV+1,d):
                s+=freq[m]
            cnt[d]=s
        total=[0]*(maxV+1)
        for d in range(1,maxV+1):
            c=cnt[d]
            total[d]=c*(c-1)//2
        exact=[0]*(maxV+1)
        for d in range(maxV,0,-1):
            s=total[d]
            for m in range(d*2,maxV+1,d):
                s-=exact[m]
            exact[d]=s
        import bisect
        # prefix cumulative
        pref=[]
        acc=0
        # pref[d] = total pairs with gcd <= d
        prefArr=[0]*(maxV+1)
        a=0
        for d in range(1,maxV+1):
            a+=exact[d]
            prefArr[d]=a
        ans=[]
        for q in queries:
            # find smallest d with prefArr[d] > q
            lo,hi=1,maxV
            while lo<hi:
                mid=(lo+hi)//2
                if prefArr[mid]>q:
                    hi=mid
                else:
                    lo=mid+1
            ans.append(lo)
        return ans

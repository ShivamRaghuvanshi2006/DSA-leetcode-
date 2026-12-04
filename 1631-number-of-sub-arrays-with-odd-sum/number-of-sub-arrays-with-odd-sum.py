class Solution:
    def numOfSubarrays(self, arr):
        MOD=10**9+7
        even,odd=1,0
        s=0
        ans=0
        for x in arr:
            s+=x
            if s%2:
                ans=(ans+even)%MOD
                odd+=1
            else:
                ans=(ans+odd)%MOD
                even+=1
        return ans

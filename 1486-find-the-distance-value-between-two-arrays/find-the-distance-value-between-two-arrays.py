class Solution:
    def findTheDistanceValue(self, arr1, arr2, d):
        arr2.sort()
        import bisect
        ans=0
        for x in arr1:
            i=bisect.bisect_left(arr2,x-d)
            if i==len(arr2) or arr2[i]>x+d:
                ans+=1
        return ans

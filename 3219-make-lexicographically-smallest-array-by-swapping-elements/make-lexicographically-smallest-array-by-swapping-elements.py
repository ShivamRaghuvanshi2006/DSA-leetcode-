class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n=len(nums)
        idx=sorted(range(n), key=lambda i: nums[i])
        groups=[]
        cur=[idx[0]] if n else []
        for k in range(1,n):
            if nums[idx[k]]-nums[idx[k-1]]<=limit:
                cur.append(idx[k])
            else:
                groups.append(cur); cur=[idx[k]]
        if cur: groups.append(cur)
        ans=[0]*n
        for g in groups:
            positions=sorted(g)
            values=sorted(nums[i] for i in g)
            for pos,val in zip(positions,values):
                ans[pos]=val
        return ans

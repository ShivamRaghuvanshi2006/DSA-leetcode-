class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        from collections import Counter, defaultdict
        cnt=Counter(nums); buckets=defaultdict(list)
        for val,c in cnt.items(): buckets[c].append(val)
        ans=[]
        for c in range(len(nums),0,-1):
            ans.extend(buckets.get(c,[]))
            if len(ans)>=k: return ans[:k]
        return ans
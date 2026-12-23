class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        import heapq
        if not nums1 or not nums2: return []
        heap=[(nums1[0]+nums2[0],0,0)]; seen={(0,0)}; res=[]
        while heap and len(res)<k:
            s,i,j=heapq.heappop(heap)
            res.append([nums1[i],nums2[j]])
            if i+1<len(nums1) and (i+1,j) not in seen:
                seen.add((i+1,j)); heapq.heappush(heap,(nums1[i+1]+nums2[j],i+1,j))
            if j+1<len(nums2) and (i,j+1) not in seen:
                seen.add((i,j+1)); heapq.heappush(heap,(nums1[i]+nums2[j+1],i,j+1))
        return res

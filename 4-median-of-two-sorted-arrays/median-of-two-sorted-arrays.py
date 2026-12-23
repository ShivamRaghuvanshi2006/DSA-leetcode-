class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        lo, hi = 0, m
        INF = float('inf')
        while lo <= hi:
            i = (lo + hi) // 2
            j = (m + n + 1) // 2 - i
            aL = nums1[i-1] if i > 0 else -INF
            aR = nums1[i] if i < m else INF
            bL = nums2[j-1] if j > 0 else -INF
            bR = nums2[j] if j < n else INF
            if aL <= bR and bL <= aR:
                if (m + n) % 2 == 1:
                    return float(max(aL, bL))
                return (max(aL, bL) + min(aR, bR)) / 2.0
            elif aL > bR:
                hi = i - 1
            else:
                lo = i + 1
        return 0.0

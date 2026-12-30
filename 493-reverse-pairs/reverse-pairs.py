class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def merge_sort(arr):
            if len(arr) <= 1:
                return arr, 0
            mid = len(arr) // 2
            left, cnt_l = merge_sort(arr[:mid])
            right, cnt_r = merge_sort(arr[mid:])
            cnt = cnt_l + cnt_r
            j = 0
            for i in range(len(left)):
                while j < len(right) and left[i] > 2 * right[j]:
                    j += 1
                cnt += j
            merged = []
            i = j2 = 0
            while i < len(left) and j2 < len(right):
                if left[i] <= right[j2]:
                    merged.append(left[i]); i += 1
                else:
                    merged.append(right[j2]); j2 += 1
            merged.extend(left[i:]); merged.extend(right[j2:])
            return merged, cnt
        _, ans = merge_sort(nums)
        return ans

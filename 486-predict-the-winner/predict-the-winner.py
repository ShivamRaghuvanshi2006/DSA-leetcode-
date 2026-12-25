class Solution:
    def predictTheWinner(self, nums) -> bool:
        from functools import lru_cache
        @lru_cache(None)
        def diff(i,j):
            if i==j: return nums[i]
            return max(nums[i]-diff(i+1,j), nums[j]-diff(i,j-1))
        return diff(0,len(nums)-1)>=0

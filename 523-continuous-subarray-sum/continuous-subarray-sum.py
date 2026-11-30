class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        seen = {0: -1}
        s = 0
        for i, v in enumerate(nums):
            s = (s + v) % k
            if s in seen:
                if i - seen[s] >= 2:
                    return True
            else:
                seen[s] = i
        return False

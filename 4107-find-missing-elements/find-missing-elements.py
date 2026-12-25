class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        s=set(nums)
        return [x for x in range(min(s), max(s)+1) if x not in s]

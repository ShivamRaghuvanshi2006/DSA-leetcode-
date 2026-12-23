class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        s=sum(nums)
        if s%2: return False
        target=s//2; dp={0}
        for x in nums:
            dp|={y+x for y in dp if y+x<=target}
            if target in dp: return True
        return target in dp

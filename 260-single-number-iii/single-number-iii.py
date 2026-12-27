class Solution:
    def singleNumber(self, nums: List[int]) -> List[int]:
        x=0
        for n in nums: x^=n
        lb=x & -x
        a=b=0
        for n in nums:
            if n & lb: a^=n
            else: b^=n
        return [a,b]
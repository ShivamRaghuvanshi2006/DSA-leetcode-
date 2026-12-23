class Solution:
    def __init__(self, nums: list[int]):
        self.m={}
        for i,x in enumerate(nums): self.m.setdefault(x,[]).append(i)
    def pick(self, target: int) -> int:
        import random
        return random.choice(self.m[target])

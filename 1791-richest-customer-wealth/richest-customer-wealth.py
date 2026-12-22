class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        return max(sum(r) for r in accounts)

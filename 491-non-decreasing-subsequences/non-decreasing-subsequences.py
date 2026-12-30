class Solution:
    def findSubsequences(self, nums: list[int]) -> list[list[int]]:
        res = []
        def backtrack(idx, path):
            if len(path) >= 2:
                res.append(list(path))
            used = set()
            for i in range(idx, len(nums)):
                if path and nums[i] < path[-1]:
                    continue
                if nums[i] in used:
                    continue
                used.add(nums[i])
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
        backtrack(0, [])
        return res

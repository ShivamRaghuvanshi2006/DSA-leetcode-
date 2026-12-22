class Solution:
    def decode(self, encoded: list[int], first: int) -> list[int]:
        res=[first]
        for x in encoded: res.append(res[-1]^x)
        return res

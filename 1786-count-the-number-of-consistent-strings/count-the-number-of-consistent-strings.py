class Solution:
    def countConsistentStrings(self, allowed: str, words: list[str]) -> int:
        s=set(allowed)
        return sum(1 for w in words if set(w)<=s)

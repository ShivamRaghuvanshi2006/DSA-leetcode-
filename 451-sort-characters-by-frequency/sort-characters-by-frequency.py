class Solution:
    def frequencySort(self, s: str) -> str:
        from collections import Counter
        return "".join(ch*n for ch,n in Counter(s).most_common())

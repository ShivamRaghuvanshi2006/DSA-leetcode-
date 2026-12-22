import re
class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        return len({int(x) for x in re.findall(r'\d+',word)})

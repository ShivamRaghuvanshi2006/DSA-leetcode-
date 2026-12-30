class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda p:p[1])
        cnt=0; cur_end=float('-inf')
        for a,b in pairs:
            if a>cur_end:
                cnt+=1; cur_end=b
        return cnt

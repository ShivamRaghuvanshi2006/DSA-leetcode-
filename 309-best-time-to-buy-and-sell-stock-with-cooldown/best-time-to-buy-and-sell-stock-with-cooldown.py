class Solution:
    def maxProfit(self, prices):
        hold=float('-inf')
        sold=rest=0
        for p in prices:
            hold,sold,rest=max(hold,rest-p),hold+p,max(sold,rest)
        return max(sold,rest)

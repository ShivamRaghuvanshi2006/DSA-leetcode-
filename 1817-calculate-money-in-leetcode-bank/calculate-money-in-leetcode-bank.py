class Solution:
    def totalMoney(self, n: int) -> int:
        return sum(1+(d-1)//7+(d-1)%7 for d in range(1,n+1))

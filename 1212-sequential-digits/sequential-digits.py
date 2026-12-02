class Solution:
    def sequentialDigits(self, low: int, high: int) -> list[int]:
        res=[]
        for start in range(1,10):
            num=start
            for d in range(start+1,10):
                num=num*10+d
                if low<=num<=high:
                    res.append(num)
                if num>high:
                    break
        return sorted(res)

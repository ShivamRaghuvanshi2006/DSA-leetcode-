class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1 or numRows>=len(s): return s
        rows=[""]*numRows; r=0; step=-1
        for ch in s:
            rows[r]+=ch
            if r==0 or r==numRows-1: step=-step
            r+=step
        return "".join(rows)

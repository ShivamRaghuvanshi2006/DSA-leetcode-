class Solution:
    def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:
        mp={p[0]:p for p in pieces}; i=0
        while i<len(arr):
            p=mp.get(arr[i])
            if not p: return False
            if arr[i:i+len(p)]!=p: return False
            i+=len(p)
        return True

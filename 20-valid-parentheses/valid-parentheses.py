class Solution:
    def isValid(self, s: str) -> bool:
        m={')':'(',']':'[','}':'{'}
        stack=[]
        for ch in s:
            if ch in m:
                if not stack or stack.pop()!=m[ch]: return False
            else: stack.append(ch)
        return not stack

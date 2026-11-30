class Solution:
    def isValid(self, code: str) -> bool:
        import re
        stack=[]
        i=0; n=len(code)
        if n<7: return False
        while i<n:
            if code.startswith('<![CDATA[',i):
                j=code.find(']]>',i)
                if j==-1: return False
                i=j+3
                if not stack: return False
            elif code.startswith('</',i):
                j=code.find('>',i)
                if j==-1: return False
                tag=code[i+2:j]
                if not (1<=len(tag)<=9 and tag.isupper() and tag.isalpha()):
                    return False
                if not stack or stack[-1]!=tag: return False
                stack.pop()
                i=j+1
                if not stack:
                    return i==n
            elif code.startswith('<',i):
                j=code.find('>',i)
                if j==-1: return False
                tag=code[i+1:j]
                if not (1<=len(tag)<=9 and tag.isupper() and tag.isalpha()):
                    return False
                stack.append(tag)
                i=j+1
            else:
                if not stack: return False
                i+=1
        return not stack

class Solution:
    def myAtoi(self, s: str) -> int:
        i=0; n=len(s)
        while i<n and s[i]==' ': i+=1
        sign=1
        if i<n and s[i] in '+-':
            sign=-1 if s[i]=='-' else 1; i+=1
        val=0
        while i<n and s[i].isdigit():
            val=val*10+(ord(s[i])-48); i+=1
            if val>2**31: break
        val*=sign
        return max(-2**31,min(2**31-1,val))

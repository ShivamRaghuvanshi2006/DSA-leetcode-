class Solution:
    def smallestSubsequence(self, s: str) -> str:
        last={c:i for i,c in enumerate(s)}
        stack=[]
        in_st=set()
        for i,c in enumerate(s):
            if c in in_st: continue
            while stack and c<stack[-1] and last[stack[-1]]>i:
                in_st.remove(stack.pop())
            stack.append(c); in_st.add(c)
        return ''.join(stack)

class Solution:
    def calculate(self, s):
        s=s+'+'
        st=[]
        num=0
        op='+'
        for ch in s:
            if ch==' ':
                continue
            if ch.isdigit():
                num=num*10+int(ch)
            else:
                if op=='+':
                    st.append(num)
                elif op=='-':
                    st.append(-num)
                elif op=='*':
                    st.append(st.pop()*num)
                else:
                    st.append(int(st.pop()/num))
                op=ch
                num=0
        return sum(st)

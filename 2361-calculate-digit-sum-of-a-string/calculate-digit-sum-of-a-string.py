class Solution:
    def digitSum(self, s, k):
        while len(s)>k:
            t=''
            for i in range(0,len(s),k):
                t+=str(sum(map(int,s[i:i+k])))
            s=t
        return s

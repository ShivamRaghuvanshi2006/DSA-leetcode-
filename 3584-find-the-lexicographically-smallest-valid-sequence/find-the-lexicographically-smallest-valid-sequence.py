class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n=len(word1); m=len(word2)
        suff=[0]*(n+1)
        for i in range(n-1,-1,-1):
            suff[i]=suff[i+1]
            if suff[i]<m and word1[i]==word2[m-1-suff[i]]:
                suff[i]+=1
        ans=[]
        j=0
        changed=False
        for i,ch in enumerate(word1):
            if j>=m:
                break
            if ch==word2[j]:
                ans.append(i); j+=1
            elif not changed and suff[i+1]>=m-j-1:
                ans.append(i); j+=1; changed=True
        return ans if j==m else []

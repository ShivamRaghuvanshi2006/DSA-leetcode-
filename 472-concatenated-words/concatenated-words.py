class Solution:
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:
        wordset=set(words); ans=[]
        for w in words:
            n=len(w); dp=[False]*(n+1); dp[0]=True
            for i in range(1,n+1):
                for j in range(i):
                    if dp[j] and w[j:i] in wordset and w[j:i]!=w:
                        dp[i]=True; break
            if dp[n]: ans.append(w)
        return ans
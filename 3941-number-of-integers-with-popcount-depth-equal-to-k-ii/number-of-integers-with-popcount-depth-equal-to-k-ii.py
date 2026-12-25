class Solution:
    def popcountDepth(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n=len(nums)
        def depth(x):
            d=0
            while x!=1: x=bin(x).count('1'); d+=1
            return d
        trees=[[0]*(n+2) for _ in range(6)]
        def add(t,idx,delta):
            i=idx+1; tr=trees[t]
            while i<=n: tr[i]+=delta; i+=i&-i
        def pref(t,idx):
            if idx<0: return 0
            i=idx+1; s=0; tr=trees[t]
            while i>0: s+=tr[i]; i-=i&-i
            return s
        deps=[depth(x) for x in nums]
        for i,d in enumerate(deps): add(d,i,1)
        ans=[]
        for q in queries:
            if q[0]==1:
                _,l,r,k=q; ans.append(pref(k,r)-pref(k,l-1))
            else:
                _,idx,val=q; nd=depth(val)
                if nd!=deps[idx]: add(deps[idx],idx,-1); add(nd,idx,1); deps[idx]=nd
        return ans

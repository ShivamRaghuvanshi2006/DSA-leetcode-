class Solution:
    def countCompleteComponents(self, n: int, edges: list[list[int]]) -> int:
        parent=list(range(n))
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        def union(a,b):
            ra,rb=find(a),find(b)
            if ra!=rb:
                parent[rb]=ra
        for a,b in edges:
            union(a,b)
        from collections import defaultdict
        cnt=defaultdict(int)
        ecnt=defaultdict(int)
        for i in range(n):
            cnt[find(i)]+=1
        for a,b in edges:
            ecnt[find(a)]+=1
        ans=0
        for r,c in cnt.items():
            if ecnt[r]==c*(c-1)//2:
                ans+=1
        return ans

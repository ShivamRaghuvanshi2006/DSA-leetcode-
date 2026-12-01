import bisect
class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries) -> list[int]:
        n=len(s)
        total=s.count('1')
        blocks=[]
        i=0
        while i<n:
            if s[i]=='1':
                st=i
                while i<n and s[i]=='1':
                    i+=1
                en=i-1
                blocks.append((st,en))
            else:
                i+=1
        m=len(blocks)
        starts=[b[0] for b in blocks]
        ends=[b[1] for b in blocks]
        leftB=[]; rightB=[]
        for idx,(st,en) in enumerate(blocks):
            lb=0 if idx==0 else blocks[idx-1][1]+1
            rb=n-1 if idx==m-1 else blocks[idx+1][0]-1
            leftB.append(lb); rightB.append(rb)
        sums=[(st-lb)+(rb-en) for st,en,lb,rb in zip(starts,ends,leftB,rightB)]
        st_table=[]
        if m>0:
            st_table.append(sums[:])
            k=1
            while (1<<k)<=m:
                prev=st_table[-1]
                sz=m-(1<<k)+1
                cur=[0]*sz
                half=1<<(k-1)
                for j in range(sz):
                    a=prev[j]; b=prev[j+half]
                    cur[j]=a if a>=b else b
                st_table.append(cur)
                k+=1
            lg=[0]*(m+1)
            for j in range(2,m+1):
                lg[j]=lg[j//2]+1
            def range_max(l,r):
                length=r-l+1
                k=lg[length]
                a=st_table[k][l]
                b=st_table[k][r-(1<<k)+1]
                return a if a>=b else b
        else:
            def range_max(l,r):
                return -10**18
        ans=[]
        for l,r in queries:
            if m==0:
                ans.append(total)
                continue
            left_idx=bisect.bisect_right(starts,l)
            right_idx=bisect.bisect_left(ends,r)-1
            if left_idx>right_idx or left_idx>=m or right_idx<0:
                ans.append(total)
                continue
            left_idx=max(left_idx,0); right_idx=min(right_idx,m-1)
            if left_idx>right_idx:
                ans.append(total)
                continue
            p=bisect.bisect_left(leftB,l,left_idx,right_idx+1)
            q=bisect.bisect_right(rightB,r,left_idx,right_idx+1)-1
            best=-1
            if p<=q:
                best=range_max(p,q)
            st0=starts[left_idx]; en0=ends[left_idx]; lb0=leftB[left_idx]; rb0=rightB[left_idx]
            g0=(st0-(l if l>lb0 else lb0))+((r if r<rb0 else rb0)-en0)
            if g0>best: best=g0
            if right_idx!=left_idx:
                st1=starts[right_idx]; en1=ends[right_idx]; lb1=leftB[right_idx]; rb1=rightB[right_idx]
                g1=(st1-(l if l>lb1 else lb1))+((r if r<rb1 else rb1)-en1)
                if g1>best: best=g1
            if best<0:
                ans.append(total)
            else:
                ans.append(total+best)
        return ans

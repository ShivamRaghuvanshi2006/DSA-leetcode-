class Solution:
    def shiftDistance(self, s: str, t: str, nextCost: List[int], previousCost: List[int]) -> int:
        nxt=nextCost+nextCost
        pref=[0]
        for v in nxt: pref.append(pref[-1]+v)
        prev=previousCost+previousCost
        prefP=[0]
        for v in prev: prefP.append(prefP[-1]+v)
        # backward using reversed indices: cost from i down k steps = sum prevCost[i],prevCost[i-1]...
        # build array P2 where index rev: for position i (0..25), stepping back uses previousCost[(i-k)%26]
        ans=0
        for ch1,ch2 in zip(s,t):
            a=ord(ch1)-97; b=ord(ch2)-97
            if a==b: continue
            fwd_steps=(b-a)%26
            fwd=pref[a+fwd_steps]-pref[a]
            back_steps=(a-b)%26
            # sum previousCost[a], a-1,... a-back_steps+1 ; map to prefP over duplicated array offset
            # use indices in duplicated prev array: start at a+26 down to a+26-back_steps+1 exclusive lower
            back=prefP[a+26+1]-prefP[a+26-back_steps+1] if False else 0
            # simpler loop over at most 25 steps per char is okay? n=1e5 *25 =2.5M fine but use formula:
            # indices (a - k) mod26 for k=0..back_steps-1 equals prev[a+26-k] in duplicated (since a+26-k in 27..52)
            # sum over segment [a+26-back_steps+1 , a+26] inclusive in prev duplicated array
            lo=a+26-back_steps+1; hi=a+26
            back=prefP[hi+1]-prefP[lo]
            ans+=fwd if fwd<back else back
        return ans

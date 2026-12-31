class Solution:
    def nodesBetweenCriticalPoints(self, head: ListNode | None) -> list[int]:
        pos=[]; i=0; prev=None; cur=head
        while cur and cur.next:
            nxt=cur.next
            if prev is not None and ((cur.val>prev and cur.val>nxt.val) or (cur.val<prev and cur.val<nxt.val)):
                pos.append(i)
            prev=cur.val; cur=nxt; i+=1
        if len(pos)<2: return [-1,-1]
        mn=min(pos[k+1]-pos[k] for k in range(len(pos)-1))
        return [mn, pos[-1]-pos[0]]

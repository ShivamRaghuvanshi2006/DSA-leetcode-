class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes=[]; stack=[head] if head else []
        while stack:
            n=stack.pop(); nodes.append(n)
            if n.next: stack.append(n.next)
            if n.child: stack.append(n.child)
        for i,n in enumerate(nodes):
            n.child=None; n.prev=nodes[i-1] if i>0 else None; n.next=nodes[i+1] if i+1<len(nodes) else None
        return head
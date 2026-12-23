class Solution:
    def findMaximumXOR(self, nums: list[int]) -> int:
        root={}
        for x in nums:
            node=root
            for b in range(31,-1,-1):
                bit=(x>>b)&1; node=node.setdefault(bit,{})
        ans=0
        for x in nums:
            node=root; cur=0
            for b in range(31,-1,-1):
                bit=(x>>b)&1
                if (1-bit) in node:
                    cur|=(1<<b); node=node[1-bit]
                else:
                    node=node[bit]
            ans=max(ans,cur)
        return ans

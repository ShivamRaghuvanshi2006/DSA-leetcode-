class Solution:
    def minCost(self, nums):
        n = len(nums)
        if n <= 2:
            return max(nums)
        if n == 3:
            # remove any two from three? Actually operation: choose any two from first three, cost max; remaining one? Wait if fewer than three remain? First op with 3 elements: choose two? No, rule: if fewer than three remain, remove all. With n=3, first op? We have 3 elements, rule1 applies (choose two from first three)? Then one remains, then second op removes it. Or could we remove all 3 at once? Rule says if fewer than three remain... with 3, not fewer, so must pick two. So cost = max(two) + remaining. Minimize: keep largest? Let sorted a<=b<=c: keep c (largest), cost = b + c? Wait remove a,b cost b, remaining c cost c => total b+c. Keep b: remove a,c cost c + b => b+c same. Keep a: remove b,c cost c + a => a+c (smallest). So answer = min = smallest + largest? Let's brute via DP below generally.
            return min(max(nums[i], nums[j]) + nums[k] for i,j,k in [(0,1,2),(0,2,1),(1,2,0)])
        INF = 10**18
        # dp[pos][l] for l<pos, pos in 0..n; use list of lists
        dp = [[0]*n for _ in range(n+3)]
        # base pos=n: dp[n][l] = nums[l]
        for l in range(n):
            dp[n][l] = nums[l]
        # pos=n-1: dp[n-1][l] = max(nums[l], nums[n-1]) for l<n-1
        if n-1 >= 0:
            mx = nums[n-1]
            row = dp[n-1]
            for l in range(n-1):
                a = nums[l]
                row[l] = a if a >= mx else mx
        for pos in range(n-2, 2, -1):
            # pos from n-2 down to 3
            row = dp[pos]
            # need dp[pos+2] rows
            nxt = dp[pos+2] if pos+2 <= n else None
            b = nums[pos]
            c = nums[pos+1]
            bc = b if b >= c else c
            for l in range(pos):
                a = nums[l]
                # opt1 keep c: max(a,b) + dp[pos+2][pos+1]
                ab = a if a >= b else b
                ac = a if a >= c else c
                o1 = ab + nxt[pos+1]
                o2 = ac + nxt[pos]
                o3 = bc + nxt[l]
                m = o1 if o1 <= o2 else o2
                if o3 < m:
                    m = o3
                row[l] = m
        # initial triple 0,1,2 with pos=3
        nxt = dp[3]
        a0, a1, a2 = nums[0], nums[1], nums[2]
        o_keep0 = (a1 if a1>=a2 else a2) + nxt[0]
        o_keep1 = (a0 if a0>=a2 else a2) + nxt[1]
        o_keep2 = (a0 if a0>=a1 else a1) + nxt[2]
        return min(o_keep0, o_keep1, o_keep2)
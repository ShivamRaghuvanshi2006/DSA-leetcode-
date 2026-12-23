class Solution:
    def minSpeedOnTime(self, dist, hour):
        n = len(dist)
        if n - 1 >= hour:
            return -1
        def ok(v):
            t = 0.0
            for i in range(n - 1):
                t += (dist[i] + v - 1) // v
            t += dist[-1] / v
            return t <= hour + 1e-9
        lo = 1
        hi = 10 ** 7
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if ok(mid):
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return ans
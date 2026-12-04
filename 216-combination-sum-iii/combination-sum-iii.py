class Solution:
    def combinationSum3(self, k, n):
        res = []
        def bt(s, left, path):
            if left == 0 and len(path) == k:
                res.append(list(path))
                return
            if left < 0 or len(path) >= k:
                return
            for i in range(s, 10):
                if i > left:
                    break
                path.append(i)
                bt(i + 1, left - i, path)
                path.pop()
        bt(1, n, [])
        return res
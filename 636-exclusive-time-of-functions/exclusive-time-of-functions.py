class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        res=[0]*n; stack=[]; prev=None
        for log in logs:
            fid,typ,ts=log.split(':'); fid=int(fid); ts=int(ts)
            if typ=='start':
                if stack: res[stack[-1]]+=ts-prev
                stack.append(fid); prev=ts
            else:
                res[fid]+=ts-prev+1
                stack.pop(); prev=ts+1
        return res

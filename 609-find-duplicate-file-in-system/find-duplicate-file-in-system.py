from collections import defaultdict
class Solution:
    def findDuplicate(self, paths: list[str]) -> list[list[str]]:
        d=defaultdict(list)
        for p in paths:
            parts=p.split(' ')
            root=parts[0]
            for f in parts[1:]:
                name,content=f[:-1].split('(',1)
                d[content].append(root+'/'+name)
        return [v for v in d.values() if len(v)>1]

class Solution:
    def outerTrees(self, trees):
        trees=sorted(map(tuple,trees))
        def cross(o,a,b):
            return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        if len(trees)<=3:
            return [list(p) for p in trees]
        lower=[]
        for p in trees:
            while len(lower)>=2 and cross(lower[-2],lower[-1],p)<0:
                lower.pop()
            lower.append(p)
        upper=[]
        for p in reversed(trees):
            while len(upper)>=2 and cross(upper[-2],upper[-1],p)<0:
                upper.pop()
            upper.append(p)
        res=set(lower+upper)
        return [list(p) for p in res]

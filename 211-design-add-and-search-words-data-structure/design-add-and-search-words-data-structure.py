class WordDictionary:
    def __init__(self):
        self.t = {}
    def addWord(self, w):
        n = self.t
        for c in w:
            if c not in n:
                n[c] = {}
            n = n[c]
        n[0] = True
    def search(self, w):
        def dfs(n, i):
            if i == len(w):
                return 0 in n
            c = w[i]
            if c == chr(46):
                for k in n:
                    if k != 0 and dfs(n[k], i + 1):
                        return True
                return False
            if c not in n:
                return False
            return dfs(n[c], i + 1)
        return dfs(self.t, 0)
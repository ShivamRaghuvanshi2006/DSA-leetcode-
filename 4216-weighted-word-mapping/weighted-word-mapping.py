class Solution:
    def mapWordWeights(self, words, weights):
        res = []
        for w in words:
            s = sum(weights[ord(c)-97] for c in w) % 26
            res.append(chr(ord('z') - s))
        return ''.join(res)
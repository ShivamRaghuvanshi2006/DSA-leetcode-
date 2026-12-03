class Solution:
    def recoverOrder(self, order, friends):
        s = set(friends)
        return [x for x in order if x in s]
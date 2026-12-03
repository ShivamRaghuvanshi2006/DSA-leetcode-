class Solution:
    def findWordsContaining(self, words, x: str):
        return [i for i, w in enumerate(words) if x in w]
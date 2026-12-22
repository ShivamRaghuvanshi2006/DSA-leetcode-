class Solution:
    def reorderSpaces(self, text: str) -> str:
        words=text.split(); spaces=text.count(' ')
        if len(words)==1: return words[0]+' '*spaces
        per=spaces//(len(words)-1); rem=spaces%(len(words)-1)
        return (' '*per).join(words)+' '*rem

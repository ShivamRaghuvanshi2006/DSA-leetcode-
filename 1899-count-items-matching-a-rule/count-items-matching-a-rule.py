class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        idx={'type':0,'color':1,'name':2}[ruleKey]
        return sum(1 for it in items if it[idx]==ruleValue)

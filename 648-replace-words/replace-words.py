class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        roots=sorted(dictionary,key=len)
        out=[]
        for w in sentence.split():
            rep=w
            for r in roots:
                if w.startswith(r): rep=r; break
            out.append(rep)
        return ' '.join(out)

class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n=len(password)
        missing=0
        if not any(c.islower() for c in password): missing+=1
        if not any(c.isupper() for c in password): missing+=1
        if not any(c.isdigit() for c in password): missing+=1
        runs=[]; i=0
        while i<n:
            j=i
            while j<n and password[j]==password[i]: j+=1
            if j-i>=3: runs.append(j-i)
            i=j
        if n<6:
            return max(missing,6-n)
        if n<=20:
            return max(missing,sum(r//3 for r in runs))
        deletions=n-20; total_del=deletions; runs=list(runs)
        while deletions>0:
            best=-1; bestkey=None
            for idx,l in enumerate(runs):
                if l<3: continue
                key=(0 if l%3==0 else 1 if l%3==1 else 2)
                if bestkey is None or key<bestkey: bestkey=key; best=idx
            if best<0: break
            runs[best]-=1; deletions-=1
        replacements=sum(r//3 for r in runs if r>=3)
        return total_del+max(missing,replacements)

class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        if '.' in queryIP and ':' not in queryIP:
            parts=queryIP.split('.')
            if len(parts)==4:
                ok=True
                for p in parts:
                    if not p.isdigit() or (len(p)>1 and p[0]=='0') or not (0<=int(p)<=255): ok=False; break
                if ok: return 'IPv4'
            return 'Neither'
        if ':' in queryIP:
            parts=queryIP.split(':')
            if len(parts)==8 and all(1<=len(p)<=4 and all(c in '0123456789abcdefABCDEF' for c in p) for p in parts): return 'IPv6'
        return 'Neither'
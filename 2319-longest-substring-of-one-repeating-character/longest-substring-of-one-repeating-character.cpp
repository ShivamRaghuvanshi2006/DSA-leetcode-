class Solution {
    struct Node{ char lc, rc; int pref, suff, best, len; };
    Node mergeNode(const Node& A, const Node& B){
        if(A.len==0) return B;
        if(B.len==0) return A;
        Node res;
        res.lc=A.lc; res.rc=B.rc; res.len=A.len+B.len;
        res.pref=A.pref + ((A.pref==A.len && A.rc==B.lc)? B.pref:0);
        res.suff=B.suff + ((B.suff==B.len && A.rc==B.lc)? A.suff:0);
        res.best=max({A.best,B.best, (A.rc==B.lc? A.suff+B.pref:0)});
        return res;
    }
    vector<Node> seg;
    void build(int idx,int l,int r,string& s){
        if(l==r){ seg[idx]={s[l],s[l],1,1,1,1}; return; }
        int mid=(l+r)/2; build(idx*2,l,mid,s); build(idx*2+1,mid+1,r,s);
        seg[idx]=mergeNode(seg[idx*2], seg[idx*2+1]);
    }
    void upd(int idx,int l,int r,int p,char c){
        if(l==r){ seg[idx]={c,c,1,1,1,1}; return; }
        int mid=(l+r)/2;
        if(p<=mid) upd(idx*2,l,mid,p,c); else upd(idx*2+1,mid+1,r,p,c);
        seg[idx]=mergeNode(seg[idx*2], seg[idx*2+1]);
    }
public:
    vector<int> longestRepeating(string s, string queryCharacters, vector<int>& queryIndices) {
        int n=s.size();
        seg.assign(4*n+4, {0,0,0,0,0,0});
        build(1,0,n-1,s);
        vector<int> ans;
        for(size_t i=0;i<queryIndices.size();i++){
            s[queryIndices[i]]=queryCharacters[i];
            upd(1,0,n-1,queryIndices[i],queryCharacters[i]);
            ans.push_back(seg[1].best);
        }
        return ans;
    }
};
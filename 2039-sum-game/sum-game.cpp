class Solution {
public:
    bool sumGame(string num) {
        int n=num.size(), diff=0, ql=0, qr=0;
        for(int i=0;i<n/2;i++){ if(num[i]=='?') ql++; else diff+=num[i]-'0'; }
        for(int i=n/2;i<n;i++){ if(num[i]=='?') qr++; else diff-=num[i]-'0'; }
        if( ((ql-qr)&1)!=0 ) return true;
        int threshold = 9*(qr-ql)/2;
        return diff!=threshold;
    }
};
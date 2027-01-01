class Solution {
public:
    string lexPalindromicPermutation(string s, string target) {
        int n=s.size(), h=n/2;
        array<int,26> cnt{}; cnt.fill(0);
        for(char ch:s) cnt[ch-'a']++;
        int odd=0, mid=-1;
        for(int c=0;c<26;c++) if(cnt[c]%2){ odd++; mid=c; }
        if(n%2==0 && odd>0) return "";
        if(n%2==1 && odd!=1) return "";
        array<int,26> half{}; half.fill(0);
        for(int c=0;c<26;c++) half[c]=cnt[c]/2;
        auto buildP=[&](const string& H)->string{
            string P=H;
            if(n%2==1) P.push_back(char('a'+mid));
            string rev=H; reverse(rev.begin(), rev.end());
            P+=rev; return P;
        };
        // candidate with H == target first half
        {
            array<int,26> c=half; bool ok=true;
            for(int i=0;i<h;i++){ int ch=target[i]-'a'; if(c[ch]==0){ ok=false; break; } c[ch]--; }
            if(ok){
                string P=buildP(target.substr(0,h));
                if(P>target) return P;
            }
        }
        for(int pos=h-1;pos>=0;pos--){
            array<int,26> c=half; bool ok=true;
            for(int i=0;i<pos;i++){ int ch=target[i]-'a'; if(c[ch]==0){ ok=false; break; } c[ch]--; }
            if(!ok) continue;
            int bump=-1;
            for(int ch=(target[pos]-'a')+1;ch<26;ch++) if(c[ch]>0){ bump=ch; break; }
            if(bump==-1) continue;
            c[bump]--;
            string H=target.substr(0,pos);
            H.push_back(char('a'+bump));
            for(int ch=0;ch<26;ch++) H.append(c[ch], char('a'+ch));
            return buildP(H);
        }
        return "";
    }
};
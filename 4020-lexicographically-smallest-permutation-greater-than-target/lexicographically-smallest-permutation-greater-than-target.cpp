class Solution {
public:
    string lexGreaterPermutation(string s, string target) {
        int n=s.size();
        array<int,26> total{}; total.fill(0);
        for(char ch:s) total[ch-'a']++;
        for(int pos=n-1;pos>=0;pos--){
            array<int,26> cnt=total;
            bool ok=true;
            for(int i=0;i<pos;i++){
                int c=target[i]-'a';
                if(cnt[c]==0){ ok=false; break; }
                cnt[c]--;
            }
            if(!ok) continue;
            int bump=-1;
            for(int c=(target[pos]-'a')+1;c<26;c++) if(cnt[c]>0){ bump=c; break; }
            if(bump==-1) continue;
            cnt[bump]--;
            string ans=target.substr(0,pos);
            ans.push_back(char('a'+bump));
            for(int c=0;c<26;c++) ans.append(cnt[c], char('a'+c));
            return ans;
        }
        return "";
    }
};
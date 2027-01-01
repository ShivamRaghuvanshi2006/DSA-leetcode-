class Solution {
public:
    string shortestBeautifulSubstring(string s, int k) {
        string ans="";
        int n=s.size();
        for(int i=0;i<n;i++){
            int cnt=0;
            for(int j=i;j<n;j++){
                if(s[j]=='1') cnt++;
                if(cnt==k){
                    string t=s.substr(i,j-i+1);
                    if(ans.empty()||t.size()<ans.size()||(t.size()==ans.size()&&t<ans)) ans=t;
                    break;
                }
            }
        }
        return ans;
    }
};
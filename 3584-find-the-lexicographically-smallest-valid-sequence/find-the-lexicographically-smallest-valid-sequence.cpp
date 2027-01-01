class Solution {
public:
    vector<int> validSequence(string word1, string word2) {
        int n=word1.size(), m=word2.size();
        vector<int> A(n+1,0), B(n+1,0);
        for(int i=n-1;i>=0;i--){
            A[i]=A[i+1];
            if(A[i+1]<m && word1[i]==word2[m-A[i+1]-1]) A[i]=A[i+1]+1;
            B[i]=B[i+1];
            if(B[i+1]<m){
                char need=word2[m-B[i+1]-1];
                if(word1[i]==need) B[i]=max(B[i], B[i+1]+1);
                B[i]=max(B[i], A[i+1]+1);
            }
        }
        if(B[0]<m) return {};
        vector<int> ans;
        int j=0; bool used=false;
        for(int i=0;i<n && j<m;i++){
            int rem=m-j;
            if(word1[i]==word2[j]){
                bool feas = used ? (A[i+1]>=rem-1) : (B[i+1]>=rem-1);
                if(feas){ ans.push_back(i); j++; continue; }
            }
            if(!used){
                if(A[i+1]>=rem-1){ ans.push_back(i); j++; used=true; continue; }
            }
        }
        if((int)ans.size()<m) return {};
        return ans;
    }
};
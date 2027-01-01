class Solution {
public:
    vector<int> lexicographicallySmallestArray(vector<int>& nums, int limit) {
        int n=nums.size();
        vector<pair<int,int>> v;
        for(int i=0;i<n;i++) v.push_back({nums[i],i});
        sort(v.begin(), v.end());
        vector<int> ans(n);
        int i=0;
        while(i<n){
            int j=i;
            while(j+1<n && v[j+1].first - v[j].first <= limit) j++;
            vector<int> idx;
            for(int k=i;k<=j;k++) idx.push_back(v[k].second);
            sort(idx.begin(), idx.end());
            for(int k=i;k<=j;k++) ans[idx[k-i]]=v[k].first;
            i=j+1;
        }
        return ans;
    }
};
class Solution {
public:
    int largestInteger(vector<int>& nums, int k) {
        unordered_map<int,int> cnt;
        int n=nums.size();
        for(int s=0;s+k<=n;s++){
            unordered_set<int> seen;
            for(int i=s;i<s+k;i++) seen.insert(nums[i]);
            for(int v:seen) cnt[v]++;
        }
        int ans=-1;
        for(auto &p:cnt) if(p.second==1) ans=max(ans,p.first);
        return ans;
    }
};
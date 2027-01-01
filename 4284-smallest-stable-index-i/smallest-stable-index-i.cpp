class Solution {
public:
    int firstStableIndex(vector<int>& nums, int k) {
        int n=nums.size();
        vector<int> sufMin(n+1, INT_MAX);
        for(int i=n-1;i>=0;i--) sufMin[i]=min(sufMin[i+1], nums[i]);
        int prefMax=INT_MIN;
        for(int i=0;i<n;i++){
            prefMax=max(prefMax, nums[i]);
            if(prefMax - sufMin[i] <= k) return i;
        }
        return -1;
    }
};
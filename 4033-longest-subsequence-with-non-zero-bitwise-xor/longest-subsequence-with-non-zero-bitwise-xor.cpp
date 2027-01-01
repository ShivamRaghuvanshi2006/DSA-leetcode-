class Solution {
public:
    int longestSubsequence(vector<int>& nums) {
        int x=0; bool any=false;
        for(int v:nums){ x^=v; if(v) any=true; }
        if(!any) return 0;
        if(x!=0) return (int)nums.size();
        return (int)nums.size()-1;
    }
};
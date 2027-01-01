class Solution {
public:
    bool uniformArray(vector<int>& nums1) {
        const int INF=2000000000;
        int minOdd=INF, minEven=INF;
        for(int x:nums1){ if(x%2) minOdd=min(minOdd,x); else minEven=min(minEven,x); }
        if(minOdd==INF || minEven==INF) return true;
        return minOdd < minEven;
    }
};
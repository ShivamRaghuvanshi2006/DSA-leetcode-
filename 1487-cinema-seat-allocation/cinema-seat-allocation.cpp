class Solution {
public:
    int maxNumberOfFamilies(int n, vector<vector<int>>& reservedSeats) {
        unordered_map<int,int> rows;
        for(auto &r:reservedSeats) rows[r[0]] |= 1<<(r[1]-1);
        long long ans=0;
        ans += 2LL*(n-(long long)rows.size());
        for(auto &p:rows){
            int mask=p.second;
            auto freeBlock=[&](int l,int r){ // 1-indexed inclusive
                for(int s=l;s<=r;s++) if(mask>>(s-1)&1) return false;
                return true;
            };
            bool b1=freeBlock(2,5), b2=freeBlock(4,7), b3=freeBlock(6,9);
            if(b1&&b3) ans+=2;
            else if(b1||b2||b3) ans+=1;
        }
        return (int)ans;
    }
};
class Solution {
public:
    long long findKthSmallest(vector<int>& coins, int k) {
        long long mn=*min_element(coins.begin(), coins.end());
        long long hi=mn*k, lo=1;
        struct Item{ long long lcm; int bits; };
        vector<Item> items;
        int m=coins.size();
        for(int mask=1; mask<(1<<m); mask++){
            long long l=1; bool over=false;
            for(int i=0;i<m;i++) if(mask>>i&1){
                long long g=std::gcd(l,(long long)coins[i]);
                __int128 nl=(__int128)(l/g)*coins[i];
                if(nl>hi){ over=true; break; }
                l=(long long)nl;
            }
            if(!over) items.push_back({l, __builtin_popcount((unsigned)mask)});
        }
        auto countLE=[&](long long x)->long long{
            __int128 total=0;
            for(auto &it:items){
                long long add=x/it.lcm;
                if(it.bits%2==1) total+=add; else total-=add;
                if(total>=k) return k; // early, further terms could subtract though? cannot early return safely
            }
            (void)0;
            return (long long)total;
        };
        // countLE early exit above is unsafe if later terms subtract; recompute safely without early exit if needed:
        auto cnt=[&](long long x)->long long{
            __int128 total=0;
            for(auto &it:items){
                long long add=x/it.lcm;
                if(it.bits%2==1) total+=add; else total-=add;
            }
            return total>= ( (__int128)4e18) ? (long long)4e18 : (long long)total;
        };
        (void)countLE;
        while(lo<hi){
            long long mid=lo+(hi-lo)/2;
            if(cnt(mid)>=k) hi=mid; else lo=mid+1;
        }
        return lo;
    }
};
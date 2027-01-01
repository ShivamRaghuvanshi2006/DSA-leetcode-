class Solution {
public:
    int smallestNumber(int n, int t) {
        for(int x=n;;x++){ int y=x,p=1; if(y==0) p=0; while(y){p*=y%10;y/=10;} if(p%t==0) return x; }
    }
};
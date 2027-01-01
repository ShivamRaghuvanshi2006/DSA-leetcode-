class Solution {
public:
    bool checkDivisibility(int n) {
        int x=n,sum=0,prod=1;
        if(x==0) prod=0;
        while(x){ int d=x%10; sum+=d; prod*=d; x/=10; }
        int d=sum+prod;
        return d!=0 && n%d==0;
    }
};
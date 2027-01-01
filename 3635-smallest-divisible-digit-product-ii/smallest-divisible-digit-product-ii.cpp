class Solution {
public:
    string smallestNumber(string num, long long t) {
        long long tmp=t;
        int A2=0,A3=0,A5=0,A7=0;
        while(tmp%2==0){tmp/=2;A2++;}
        while(tmp%3==0){tmp/=3;A3++;}
        while(tmp%5==0){tmp/=5;A5++;}
        while(tmp%7==0){tmp/=7;A7++;}
        if(tmp>1) return "-1";
        int d2[10]={0,0,1,0,2,0,1,0,3,0};
        int d3[10]={0,0,0,1,0,0,1,0,0,2};
        int d5[10]={0,0,0,0,0,1,0,0,0,0};
        int d7[10]={0,0,0,0,0,0,0,1,0,0};
        auto ceilDiv=[&](int a,int b){ return a<=0?0:(a+b-1)/b; };
        function<int(int,int,int,int)> minDigits = [&](int a2,int a3,int a5,int a7)->int{
            int best=1e9;
            int lim=min(a2,a3);
            for(int c=0;c<=lim;c++){
                int cand=c+ceilDiv(a2-c,3)+ceilDiv(a3-c,2);
                best=min(best,cand);
            }
            return a5+a7+best;
        };
        int n=num.size();
        vector<char> prefZero(n+1,1);
        vector<array<int,4>> pref(n+1);
        pref[0]={0,0,0,0};
        for(int i=0;i<n;i++){
            int d=num[i]-'0';
            prefZero[i+1]=prefZero[i] && (d!=0);
            pref[i+1]=pref[i];
            if(d>=1&&d<=9){
                pref[i+1][0]=min(A2,pref[i+1][0]+d2[d]);
                pref[i+1][1]=min(A3,pref[i+1][1]+d3[d]);
                pref[i+1][2]=min(A5,pref[i+1][2]+d5[d]);
                pref[i+1][3]=min(A7,pref[i+1][3]+d7[d]);
            }
        }
        if(prefZero[n] && pref[n][0]>=A2 && pref[n][1]>=A3 && pref[n][2]>=A5 && pref[n][3]>=A7) return num;
        for(int pos=n-1;pos>=0;pos--){
            if(!prefZero[pos]) continue;
            int start=max(1,(num[pos]-'0')+1);
            for(int d=start;d<=9;d++){
                int a2=max(0,A2-pref[pos][0]-d2[d]);
                int a3=max(0,A3-pref[pos][1]-d3[d]);
                int a5=max(0,A5-pref[pos][2]-d5[d]);
                int a7=max(0,A7-pref[pos][3]-d7[d]);
                int rem=n-pos-1;
                if(minDigits(a2,a3,a5,a7)>rem) continue;
                string ans=num.substr(0,pos);
                ans.push_back('0'+d);
                int ca2=a2,ca3=a3,ca5=a5,ca7=a7;
                for(int i=pos+1;i<n;i++){
                    int remAfter=n-i-1;
                    for(int dd=1;dd<=9;dd++){
                        int na2=max(0,ca2-d2[dd]);
                        int na3=max(0,ca3-d3[dd]);
                        int na5=max(0,ca5-d5[dd]);
                        int na7=max(0,ca7-d7[dd]);
                        if(minDigits(na2,na3,na5,na7)<=remAfter){ ans.push_back('0'+dd); ca2=na2;ca3=na3;ca5=na5;ca7=na7; break; }
                    }
                }
                return ans;
            }
        }
        int needLen=max(n+1, minDigits(A2,A3,A5,A7));
        string ans; ans.reserve(needLen);
        int ca2=A2,ca3=A3,ca5=A5,ca7=A7;
        for(int i=0;i<needLen;i++){
            int remAfter=needLen-i-1;
            for(int dd=1;dd<=9;dd++){
                int na2=max(0,ca2-d2[dd]);
                int na3=max(0,ca3-d3[dd]);
                int na5=max(0,ca5-d5[dd]);
                int na7=max(0,ca7-d7[dd]);
                if(minDigits(na2,na3,na5,na7)<=remAfter){ ans.push_back('0'+dd); ca2=na2;ca3=na3;ca5=na5;ca7=na7; break; }
            }
        }
        return ans;
    }
};
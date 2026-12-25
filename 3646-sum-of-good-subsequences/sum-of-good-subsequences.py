class Solution:
    def sumOfGoodSubsequences(self, nums: List[int]) -> int:
        MOD=10**9+7
        mx=max(nums)+2
        cnt=[0]*(mx+2)
        ssum=[0]*(mx+2)
        ans=0
        for v in nums:
            c_ext=0; s_ext=0
            if v>0:
                c_ext+=cnt[v-1]; s_ext+=ssum[v-1]
            c_ext+=cnt[v+1]; s_ext+=ssum[v+1]
            c_ext%=MOD; s_ext%=MOD
            new_c=(1+c_ext)%MOD
            new_s=(v + s_ext + c_ext*v)%MOD
            cnt[v]=(cnt[v]+new_c)%MOD
            ssum[v]=(ssum[v]+new_s)%MOD
            ans=(ans+new_s)%MOD
        return ans

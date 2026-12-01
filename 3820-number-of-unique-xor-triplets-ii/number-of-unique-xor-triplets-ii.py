import numpy as np
class Solution:
    def uniqueXorTriplets(self, nums) -> int:
        D=list(set(nums))
        import numpy as np
        a=np.array(D,dtype=np.int64)
        P=np.bitwise_xor.outer(a,a).ravel()
        Pu=np.unique(P)
        T=np.bitwise_xor.outer(Pu,a).ravel()
        Tu=np.unique(T)
        return int(Tu.size)

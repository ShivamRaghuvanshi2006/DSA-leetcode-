class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x:-x[1]); ans=0
        for cnt,unit in boxTypes:
            take=min(cnt,truckSize); ans+=take*unit; truckSize-=take
            if truckSize==0: break
        return ans

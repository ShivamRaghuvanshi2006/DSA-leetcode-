class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        states=minutesToTest//minutesToDie+1; pigs=0; cover=1
        while cover<buckets: cover*=states; pigs+=1
        return pigs
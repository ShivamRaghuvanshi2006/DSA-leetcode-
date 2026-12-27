class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        s=sorted(nums); n=len(s); m=(n+1)//2
        small=s[:m][::-1]; large=s[m:][::-1]
        nums[0::2]=small; nums[1::2]=large
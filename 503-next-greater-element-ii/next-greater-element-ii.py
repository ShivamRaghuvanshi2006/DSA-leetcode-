class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n=len(nums); res=[-1]*n; stack=[]
        for i in range(2*n-1,-1,-1):
            while stack and nums[stack[-1]%n]<=nums[i%n]:
                stack.pop()
            if stack: res[i%n]=nums[stack[-1]%n]
            stack.append(i)
        return res

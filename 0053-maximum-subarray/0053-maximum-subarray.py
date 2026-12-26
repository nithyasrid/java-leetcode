class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        best = end = nums[0]
        for i in range(1,len(nums)):
            end = max(nums[i],end+nums[i])
            best = max(end, best )
        return best 

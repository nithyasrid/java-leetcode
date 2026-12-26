from collections import Counter 
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counts = Counter(nums)
        limit = len(nums)//2
        for num , freq in counts.items():
            if freq > limit :
                 return num
        return -1
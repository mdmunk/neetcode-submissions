class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = 1
        nums = sorted(nums)
        for i in nums:
            if count == len(nums):
                return False
            elif i == nums[count]:
                return True
            else:
                count += 1
        return False
        
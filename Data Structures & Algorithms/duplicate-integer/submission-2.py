class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()

        for i in range(1, len(nums)):
            j = i - 1
            if nums[j] == nums[i]:
                return True

        return False

        
class Solution:
    def findMin(self, nums: List[int]) -> int:
        r = len(nums) - 1
        l = 0

        while l<r:
            m = (l+r) // 2

            if nums[m] <= nums[r]:
                r = m
            elif nums[m] > nums[r]:
                l = m+1

        return nums[r]
        
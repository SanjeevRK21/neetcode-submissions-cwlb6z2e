class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = {}

        for i, n in enumerate(nums):
            counterpart = target - n
            if counterpart in a:
                return [a[counterpart], i]

            a[n] = i

        return []
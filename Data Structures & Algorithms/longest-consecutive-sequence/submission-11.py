class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        sety = set(nums)

        for i in sety:
            if i-1 not in sety:
                best = 1

                while i + best in sety:
                    best +=1

                longest = max(best, longest)

        return longest 
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        s = set(nums)
        count_longest = 0

        for num in s:
            count_current = 1
            while num+count_current in s:
                count_current += 1

            count_longest = max(count_longest, count_current)

        return count_longest
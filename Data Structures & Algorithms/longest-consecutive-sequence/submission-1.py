class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return len(nums)

        s = set(nums)
        count_longest = 0

        for num in nums:
            count_current = 0
            current_val = num
            while current_val in s:
                count_current += 1
                current_val -= 1
            count_longest = max(count_longest, count_current)

        return count_longest
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)

        s = set(nums)
        longest = 0
        for n in nums:
            if (n - 1) not in s:
                lenght = 0
                while (n + lenght) in s:
                    lenght += 1
                longest = max(lenght, longest)

        return longest
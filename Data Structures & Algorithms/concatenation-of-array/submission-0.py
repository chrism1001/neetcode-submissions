class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        l = len(nums)
        result = [0] * (l * 2)
        print(result)

        for i in range(l):
            result[i], result[i + l] = nums[i], nums[i]

        return result
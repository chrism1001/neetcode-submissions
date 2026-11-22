class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort nums
        # loop through nums
        # break if nums[0] > 0
        # skip duplicate left values
        # initialize l, r pointers l = i + 1, r = len(s)-1
        # check sum
        # decrement and increment l and right depending on if theyre greater than or less than to 0
        # if sum equal to 0 add to result list

        nums.sort()
        res = []
        for i in range(len(nums)):
            if nums[0] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue
            l, r = i+1, len(nums)-1
            while l < r:
                summation = nums[i] + nums[l] + nums[r]
                if summation < 0:
                    l += 1
                elif summation > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1

        return res
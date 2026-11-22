class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        container = {}
        for i in range(len(nums)):
            difference = target - nums[i]
            
            if difference not in container:
                container[nums[i]] = i
            else:
                return {container[difference], i}

        return {}

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        frequency = [[] for i in range(len(nums) + 1)]
        res = []

        for num in nums:
            if num not in d:
                d[num] = 1
            else:
                d[num] += 1

        for key, val in d.items():
            frequency[val].append(key)

        for i in range(len(frequency)-1, -1, -1):
            if len(frequency[i]) == 0:
                continue

            for j in range(len(frequency[i])):
                if k == 0:
                    break

                res.append(frequency[i][j])
                k -= 1
                
        return res
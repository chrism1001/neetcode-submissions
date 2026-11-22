class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        container = []

        for num in nums:
            if num not in d:
                d[num] = 1
            else:
                d[num] += 1

        for key, val in d.items():
            heapq.heappush(container, tuple((val, key)))

            while len(container) > k:
                heapq.heappop(container)

        res = []
        while len(container) != 0:
            res.append(heapq.heappop(container)[1])
        return res

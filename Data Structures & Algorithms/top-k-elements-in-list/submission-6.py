class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        buckets = [[] for i in range(len(nums) + 1)]
        
        for n in nums:
            counts[n] += 1
        for key, val in counts.items():
            buckets[val].append(key)

        result = []
        for i in range(len(buckets)-1, -1, -1):
            if not buckets[i]:
                continue
            if k == 0:
                break

            for j in range(len(buckets[i])):
                if k == 0:
                    break

                result.append(buckets[i][j])
                k -= 1

        return result
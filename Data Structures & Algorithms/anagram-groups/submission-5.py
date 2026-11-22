class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]

        d = {}
        for s in strs:
            counts = [0]*26
            for c in s:
                counts[ord(c) - ord('a')] += 1
            
            if tuple(counts) not in d:
                d[tuple(counts)] = [s]
            else:
                d[tuple(counts)].append(s)

        return d.values()
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) <= 1:
            return [strs]

        m = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            
            if tuple(count) not in m:
                m[tuple(count)] = [s]
            else:
                m[tuple(count)].append(s)
        
        return m.values()
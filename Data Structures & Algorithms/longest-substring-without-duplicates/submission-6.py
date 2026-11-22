class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        container = []
        result = 0
         
        l = 0
        for r in range(len(s)):
            while s[r] in container:
                container.remove(s[l])
                l += 1

            container.append(s[r])
            if len(container) > result:
                result = max(result, len(container))

        return result
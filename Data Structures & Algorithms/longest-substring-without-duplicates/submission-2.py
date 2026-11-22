class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        i, j = 0, 0
        longest = 0
        container = []
        while j < len(s):
            if s[j] not in container:
                container.append(s[j])
                j += 1
                longest = max(longest, len(container))
            else:
                while s[j] in container:
                    container.pop(0)
                i = j

        return longest
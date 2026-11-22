class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        l = 0
        longest = 0
        container = set()
        for r in range(len(s)):
            while s[r] in container:
                container.remove(s[l])
                l += 1
            container.add(s[r])
            longest = max(longest, r - l + 1)

        return longest
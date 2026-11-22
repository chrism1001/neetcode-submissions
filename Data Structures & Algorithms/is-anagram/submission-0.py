class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        container = {}
        for c in s:
            if c not in container:
                container[c] = 1
            else:
                container[c] += 1
        for c in t:
            if c not in container:
                return False
            else:
                container[c] -= 1

        for key, val in container.items():
            if val != 0:
                return False
        
        return True
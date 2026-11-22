class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        counts_s1 = {}
        for c in s1:
            counts_s1[c] = 1 + counts_s1.get(c, 0)

        i, j = 0, len(s1)-1
        while j < len(s2):
            current_s = s2[i:j+1]
            print(current_s)
            counts_s = {}
            for c in current_s:
                counts_s[c] = 1 + counts_s.get(c, 0)

            if counts_s == counts_s1:
                return True
            i += 1
            j += 1

        return False


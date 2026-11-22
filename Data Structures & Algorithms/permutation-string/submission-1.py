class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts = {}

        for c in s1:
            counts[c] = 1 + counts.get(c, 0)

        for i in range(len(s2)):
            if s2[i] not in counts:
                continue

            current_counts = {}
            j = i
            while j < len(s2) and j < len(s1)+i:
                current_counts[s2[j]] = 1 + current_counts.get(s2[j], 0)
                if current_counts == counts:
                    return True
                j += 1

        return False


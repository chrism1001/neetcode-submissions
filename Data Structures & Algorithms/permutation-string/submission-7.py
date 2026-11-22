class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = {}
        for s in s1:
            count1[s] = 1 + count1.get(s, 0)

        l, r = 0, len(s1)-1
        while r < len(s2):
            s3 = s2[l:r+1]
            
            count2 = {}
            for s in s3:
                count2[s] = 1 + count2.get(s, 0)

            if count1 == count2:
                return True

            l += 1
            r += 1

        return False

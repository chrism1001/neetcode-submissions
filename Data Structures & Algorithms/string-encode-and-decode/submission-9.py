class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) < 1:
            return ""
        
        e = ""
        for s in strs:
            e += str(len(s)) + "#" + s

        return e


    def decode(self, s: str) -> List[str]:
        if len(s) < 1:
            return []

        d = []
        left, right = 0, 0
        while left < len(s):
            while right < len(s) and s[right] != "#":
                right += 1

            length = int(s[left:right])
            left = right + 1
            right += length + 1
            d.append(s[left:right])
            left = right

        return d

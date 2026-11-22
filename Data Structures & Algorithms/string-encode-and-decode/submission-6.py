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
        i, j = 0, 0
        while i < len(s):
            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            i = j + 1
            j += length + 1
            d.append(s[i:j])
            i = j

        return d



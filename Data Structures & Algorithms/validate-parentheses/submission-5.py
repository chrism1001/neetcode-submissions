class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False

        parens = {
            "]": "[",
            "}": "{",
            ")": "("
        }
        container = []

        for p in s:
            if p not in parens:
                container.append(p)
                continue
            if len(container) == 0 or container[-1] != parens[p]:
                return False
            container.pop()

        return len(container) == 0
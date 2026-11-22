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
            if p in parens and len(container) > 0 and container[-1] == parens[p]:
                container.pop(-1)
            else:
                container.append(p)

        return len(container) == 0
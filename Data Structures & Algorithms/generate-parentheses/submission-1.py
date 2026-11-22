class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        result = []

        def backtrack(open_count: int, closed_count: int):
            if closed_count == n:
                result.append("".join(stack))
                return

            if open_count < n:
                stack.append("(")
                backtrack(open_count+1, closed_count)
                stack.pop()
            if open_count > closed_count:
                stack.append(")")
                backtrack(open_count, closed_count+1)
                stack.pop()

        backtrack(0, 0)
        return result


"""
open_count = 3
closed_count = 0
((()))
"""
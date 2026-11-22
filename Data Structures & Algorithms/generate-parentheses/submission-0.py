class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        container = []
        result = []

        def helper(open_count: int, closed_count: int):
            if open_count == closed_count == n:
                result.append("".join(container))
                return
            
            if open_count < n:
                container.append("(")
                helper(open_count + 1, closed_count)
                container.pop()
            if open_count > closed_count:
                container.append(")")
                helper(open_count, closed_count + 1)
                container.pop()

        helper(0, 0)
        return result
        
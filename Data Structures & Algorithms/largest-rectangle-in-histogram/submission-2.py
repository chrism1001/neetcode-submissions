class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        if len(heights) == 1:
            return heights[0]

        stack = []
        max_area = 0
        for i, h in enumerate(heights):
            start = i
            while len(stack) > 0 and h < stack[-1][1]:
                stack_i, stack_h = stack.pop()
                max_area = max(max_area, stack_h * (i - stack_i))
                start = stack_i
            stack.append((start, h))

        for i, h in stack:
            max_area = max(max_area, h * (len(heights) - i))
        return max_area
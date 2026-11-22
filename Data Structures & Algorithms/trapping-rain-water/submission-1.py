class Solution:
    def trap(self, height: List[int]) -> int:
        max_area = 0
        for i in range(len(height)):
            max_left, max_right = 0, 0
            for l in range(0, i):
                max_left = max(max_left, height[l])
            for r in range(len(height)-1, i, -1):
                max_right = max(max_right, height[r])

            water = min(max_left, max_right) - height[i]
            if water > 0:
                max_area += water

        return max_area
            
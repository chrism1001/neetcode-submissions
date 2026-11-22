class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) <= 2:
            return 0

        max_area = 0

        max_left = [0]*len(height)
        current_max_left = 0
        for i in range(len(height)):
            max_left[i] = current_max_left
            current_max_left = max(current_max_left, height[i])

        max_right = [0]*len(height)
        current_max_right = 0
        for i in range(len(height)-1, -1, -1):
            max_right[i] = current_max_right
            current_max_right = max(current_max_right, height[i])

        for i in range(len(max_left)):
            water = min(max_left[i], max_right[i]) - height[i]
            if water > 0:
                max_area += water

        return max_area
            
class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        left = 0
        right = len(height) - 1
        area = 0
        right_max = height[right]
        left_max = height[left]
        while left < right:
            left_height = height[left]
            right_height = height[right]

            if left_height <= right_height:
                left += 1
                left_max = max(left_max, height[left])
                area += left_max - height[left]
            else:
                right -= 1
                right_max = max(right_max, height[right])
                area += right_max - height[right]
        return area
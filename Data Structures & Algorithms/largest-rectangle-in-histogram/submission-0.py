class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        n = len(heights)
        max_area = 0

        for i in range(n+1):
            while stack and ( i == n or heights[stack[-1]] >= heights[i]):
                h = heights[stack.pop()]
                w = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, w*h)
            stack.append(i)
        return max_area







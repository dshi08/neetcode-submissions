class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        largest = 0
        while i < j:
            c_area = (j-i) * min(heights[j], heights[i])
            largest = max(largest, c_area)
            if heights[j] < heights[i]:
                j -= 1
            else:
                i += 1
        return largest

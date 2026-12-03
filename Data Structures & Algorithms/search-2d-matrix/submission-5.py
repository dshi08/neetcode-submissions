class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        while len(matrix) > 1:
            mid = (len(matrix) - 1) // 2
            if matrix[mid][0] == target or matrix[mid][-1] == target:
                return True
            elif matrix[mid][0] > target:
                matrix = matrix[:mid]
            elif matrix[mid][-1] < target:
                matrix = matrix[mid+1:]
            else:
                matrix = matrix[mid:mid+1]

        if not matrix:
            return False
        i = 0
        j = len(matrix[0]) - 1

        while i <= j:
            mid = i + (j-i) // 2
            if matrix[0][mid] == target:
                return True
            elif matrix[0][mid] > target:
                j = mid - 1
            elif matrix[0][mid] < target:
                i = mid + 1
        return False

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums) - 1

        while i <= j:
            mid = i + (j-i) // 2
            if nums[mid] == target:
                return mid
            elif nums[i] == target:
                return i
            elif nums[j] == target:
                return j
            elif (nums[i] <= nums[mid] and (nums[mid] > target and nums[i] < target)) or (nums[i] > nums[mid] and (nums[mid] > target or nums[i] < target)):
                j = mid - 1
            else:
                i = mid + 1
        return -1
            
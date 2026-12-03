class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums) - 1
        while i <= j:
            mid = i + (j - i) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                j = mid - 1
            elif nums[mid] < target:
                i = mid + 1
        return -1

nums=[-1,0,2,4,6,8]

target=4
      
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        c = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in c:
                return [c[diff], i]
            else:
                c[num] = i
            
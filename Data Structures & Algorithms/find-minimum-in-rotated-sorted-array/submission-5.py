class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return min(nums)
        
        mid = (len(nums) - 1) // 2

        first = nums[:mid]
        second = nums[mid:]

        print(first)
            
        i = 0
        j = len(first) - 1
        min1 = first[i + (j-i)]
        prev = first[i + (j-i)]
        while i <= j:
            mid = i + (j-i) // 2
            if first[mid] < prev: # if decreased
                min1 = first[mid]
                prev = first[mid]
                j = mid - 1
            else:
                i = mid + 1
        
        i = 0
        j = len(second) - 1

        min2 = second[i + (j-i)]
        prev = second[i + (j-i)]
        while i <= j:
            mid = i + (j-i) // 2
            if second[mid] < prev: # if decreased
                min2 = second[mid]
                prev = second[mid]
                j = mid - 1
            else:
                i = mid + 1
        return min(min1, min2)
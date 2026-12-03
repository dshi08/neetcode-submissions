class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        starts = []
        for num in seen:
            if (num - 1) not in seen:
                starts.append(num)
        
        max_count = 0
        count = 1 if starts else 0
        for num in starts:
            while (num + 1) in seen:
                count += 1
                num += 1
            else:
                if max_count < count:
                    max_count = count
                count = 1
        return max_count

                    

        
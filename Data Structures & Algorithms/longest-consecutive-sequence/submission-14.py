class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        longest = 0
        for num in seen:
            if (num - 1) not in seen:
                current_num = num
                curr_streak = 1

                while (current_num + 1) in seen:
                    curr_streak += 1
                    current_num += 1
                longest = max(longest, curr_streak)

        return longest
                    

        
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min = 101
        max_prof = 0
        i = 0
        while i < len(prices):
            if prices[i] < min:
                min = prices[i]
                i += 1
            else:
                profit = prices[i] - min
                max_prof = max(max_prof, profit)
                i += 1
        return max_prof
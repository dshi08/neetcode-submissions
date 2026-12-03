class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = 101
        max_prof = 0
        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = price - min_price
                max_prof = max(max_prof, profit)
        return max_prof
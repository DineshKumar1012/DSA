class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_prices=prices[0]
        max_profit=0
        for i in prices:
            if i< min_prices:
                min_prices= i
            profit = i- min_prices
            if profit > max_profit:
                max_profit = profit
        return max_profit

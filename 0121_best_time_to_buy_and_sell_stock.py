# LeetCode 121 - Best Time to Buy and Sell Stock

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for i in range(1, len(prices)):
            profit = prices[i] - min_price

            if profit > max_profit:
                max_profit = profit

            if prices[i] < min_price:
                min_price = prices[i]

        return max_profit


# Example 1:
# prices = [7, 1, 5, 3, 6, 4]
# Output: 5

# Example 2:
# prices = [7, 6, 4, 3, 1]
# Output: 0

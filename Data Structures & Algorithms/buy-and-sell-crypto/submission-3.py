class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = prices[0]
        max_profit = 0
        if len(prices) == 1:
            return 0

        for i in prices:
            if i < minimum:
                minimum = i
            check = i - minimum
            if check > max_profit:
                max_profit = check

        return max_profit


        
        
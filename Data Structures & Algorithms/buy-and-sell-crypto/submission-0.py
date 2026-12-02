class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_seen = prices[0]
        max_profit = 0
        for i in range(1,len(prices)):
            if (prices[i] < min_seen):
                min_seen = prices[i]
                print(min_seen)
            test_max_profit = prices[i] - min_seen
            if (test_max_profit > max_profit):
                max_profit = test_max_profit
        return max_profit

            

        
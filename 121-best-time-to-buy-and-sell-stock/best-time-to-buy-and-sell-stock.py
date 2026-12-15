class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # # approach 1
        # maxi = float('-inf')
        # for i in range(len(prices)):
        #     for j in range(i, len(prices)):
        #         if prices[i] <= prices[j]:
        #             profit = prices[j] - prices[i]
        #             maxi = max(profit, maxi)
        # return maxi
        # approach 2
        mini = float('inf')
        maxi = 0
        for price in prices:
            mini =  min(price, mini)
            profit = price - mini
            maxi = max(profit, maxi)
        return maxi
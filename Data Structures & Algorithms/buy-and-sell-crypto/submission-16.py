class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        #trying a different appraoch

        left=0
        right =1
        max_profit=0
        while right<len(prices):
            if prices[left]<prices[right]:
                profit = prices[right]-prices[left]
                max_profit = max(profit, max_profit)
            elif prices[left]>prices[right]:
                left=right
            right+=1
        return max_profit
            

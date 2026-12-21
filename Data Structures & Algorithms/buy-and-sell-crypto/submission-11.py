class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #we need to keep track of min and max 
        # two pointer but we need to aslo ensure max is after min and max-min>0
        # left=0
        # right = len(prices)-1

        # min_buy = float('inf')
        # max_sell = float('-inf')
        # max_profit=max(0, max_sell - min_buy)
        # while(left<right):
        #     if prices[left]<min_buy:
        #         min_buy=prices[left]
        #     if prices[left+1]<=prices[left]:
        #         left+=1

        #     if prices[right]>max_sell:
        #         max_sell = prices[right]
        #     if prices[right-1]>=prices[right]:
        #         right-=1
        #     max_profit = max(max_profit, max_sell-min_buy)

        # return max_profit

        #trying a different appraoch

        left=0
        right =1
        max_profit=0
        while right<len(prices):
            if prices[left]<prices[right]:
                profit = prices[right]-prices[left]
                max_profit = max(profit, max_profit)
                right+=1
            elif prices[left]>prices[right]:
                left=right
                right+=1
            else:
                # left+=1
                right+=1

        return max_profit
            

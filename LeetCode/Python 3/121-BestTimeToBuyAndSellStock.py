class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit=0
        i=0
        for j in range(1,len(prices)):
            if prices[j]<prices[i]:
                i=j
            else:
                if prices[j]-prices[i]>profit:
                    profit=prices[j]-prices[i]
        return profit
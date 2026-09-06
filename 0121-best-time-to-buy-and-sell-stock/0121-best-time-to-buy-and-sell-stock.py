class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxprofit=0
        l=0
        r=1
        while l<r and r<len(prices):
            profit=prices[r]-prices[l]
            if maxprofit<profit:
                maxprofit=profit
            if prices[l] >= prices[r]:
                l=r # if buying is high from sell so not to check
            r+=1 # r proceed by one 
        return maxprofit
        
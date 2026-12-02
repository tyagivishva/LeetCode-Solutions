class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        n = len(prices)
        min_price = float("inf")
        max_profit = 0 

        
        for price in prices:
            # Sets the buying rate
            if price < min_price:
                min_price = price
            # Maximum profit from buying rate to the next maximum 
            elif price - min_price > max_profit:
                max_profit = price - min_price
        
        return max_profit
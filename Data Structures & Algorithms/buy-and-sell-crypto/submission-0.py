class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        res = 0
        l,r= 0, len(prices)-1
    ######
        while l<r:
                
            diff = prices[r] - prices[l]
            res = max (res,diff)

            if prices[l]> prices[r]:
                l+=1
            else:
                r-=1
        return res
class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort()
        n=len(piles)
        s=0
        i=n-2
        while i>=n//3:
            s+=piles[i]
            i-=2
        return s
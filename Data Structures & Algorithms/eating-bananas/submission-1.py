class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        s_piles = sorted(piles)
        i = 1
        j = s_piles[-1]
        
        while i <= j:
            mid = i + (j-i) // 2
            t = 0
            for pile in piles:
                t += math.ceil(pile / mid)
            if t > h:
                i = mid + 1
            else:
                j = mid - 1
        return i
            





        
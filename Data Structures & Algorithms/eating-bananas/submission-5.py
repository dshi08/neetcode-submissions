class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        i = 1
        j = max(piles)
        
        while i <= j:
            mid = i + (j-i) // 2
            t = 0
            for pile in piles:
                t += math.ceil(pile / mid)
                if t > h:
                    i = mid + 1
                    continue
            if t > h:
                i = mid + 1
            else:
                j = mid - 1
        return i
            





        
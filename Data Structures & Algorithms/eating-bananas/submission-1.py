from typing import List

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        total = sum(piles)
        lo = max(1, (total + h - 1) // h)   
        hi = max(piles)                     

        while lo < hi:
            mid = (lo + hi) // 2
            m1 = mid - 1
            hours = 0

            for p in piles:
                hours += (p + m1) // mid
                if hours > h:                
                    break

            if hours <= h:
                hi = mid
            else:
                lo = mid + 1

        return lo
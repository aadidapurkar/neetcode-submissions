class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        upperBoundK = max(piles)
        lo, hi, iterCount = 1, upperBoundK, 1
        while lo <= hi:
            mid = lo + ((hi-lo)//2)
            # mid represents a value of k, a possible solution
            t = self.timeToEatPile(piles, mid)
            print(f" Iter {iterCount} Lo {lo} Hi {hi} -- Hrs to eat piles with mid/k-val of {mid} - {t}")
            # t > h might need to increase k
            if t > h:
                #print(f"K too low")
                lo = mid + 1
            
            # t < h we might need to decrease k but it also might be the sweet spot
            elif t <= h:
                if mid == 1:
                    print(f"Return 2")
                    return mid
                tKSub1 = self.timeToEatPile(piles, mid-1)
                if tKSub1 > h: # decreasing k from here would be impossible hence we found the min
                    print(f"Return 3")
                    return mid
                else:
                    #print(f"K too high")
                    hi = mid - 1
            #print(f"End of iter {iterCount} Lo {lo} Hi {hi}")
            iterCount += 1

    def timeToEatPile(self, piles, k):
        hrs = 0
        for pile in piles:
            hrs += math.ceil(pile/k)
        return hrs
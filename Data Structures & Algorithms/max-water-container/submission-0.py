# lc 11

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # if we choose bars i,j --> max water = min(heights[i],heights[j])*j-i
        # note array not in sorted order
        # naive would be n^2, considering all possible pairs of i,j

        # if we choose to move both ptrs
        # then we know we are going to decrease an operand of the multiplication by 2 for the next calc

        # if we choose to move one ptr,
        # then we know we are going to decrease an operand of mul by 1 for the next calc

        leftPtr, rightPtr, maxCap = 0, len(heights)-1, float('-inf')
        while leftPtr < rightPtr:
            cap = self.getWaterCapacity(leftPtr, heights[leftPtr], rightPtr, heights[rightPtr])
            maxCap = max(maxCap, cap)
            if heights[leftPtr] > heights[rightPtr]:
                rightPtr -= 1
            else:
                leftPtr += 1
        return maxCap
    def getWaterCapacity(self, i, h1, j, h2):
        return (
            abs(j-i) * abs(min(h1,h2)) 
        )

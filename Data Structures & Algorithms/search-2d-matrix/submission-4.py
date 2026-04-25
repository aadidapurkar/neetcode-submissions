class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        nElems = m * n
        lo, hi = 0, nElems - 1

        while lo <= hi:
            midSimple = lo + ((hi - lo)//2)
            midR, midC = self.midMapper(midSimple, n)
            midVal = matrix[midR][midC]

            if midVal == target:
                return True
            elif target > midVal: # exclude lhs
                lo = midSimple + 1
            else: # exclude rhs
                hi = midSimple - 1

        return False # while loop didnt find target
        
    def midMapper(self, midIdx1D, numCols):
        midRow = midIdx1D // numCols
        midCol = midIdx1D % numCols
        return (midRow, midCol)

# LC 74
# when calculating the general formulas for calculations 
# you can easily mislead yourself into thinking you got the right 
# formula because when the idncises u are working with are small relatively close numbers
# like 1,2,3,0, its easy to accidentally luck out with the wrong formula

# being confident with indexing, slicing, and not getting off by 1 errors
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n, iterCount = len(matrix), len(matrix[0]), 1
        lo, hi = (0,0), (m-1, n-1)
        # conditions - checking that lo doesnt exceed high, (negative definition is easier)
        # if applicable, lo and hi's change from last iter needs to be validated (probably isnt the cleanest way to do it)
        while (not (lo[1] > hi[1] and lo[0] > hi[0])) and (lo[0] <= len(matrix)-1) and (lo[1] <= len(matrix[0])-1) and (hi[0] <= len(matrix)-1) and (hi[1] <= len(matrix[0])-1):
            if iterCount >= 50:
                break
            # Calculate mid
            hiSubLo = (hi[0]-lo[0],hi[1]-lo[1]) # difference between hi and lo
            numElementsBeingConsidered = (hiSubLo[0]+1)*n - ((n-1)-(hiSubLo[1])) # total consideration window rn
            midContextTotalElems = numElementsBeingConsidered // 2 # how many elements to incr from starting at lo
            #print(f" Lo {lo} Hi {hi} Hi-Lo {hiSubLo} numElementsBeingConsidered {numElementsBeingConsidered} midContextTotalElems {midContextTotalElems}")
            mid = (lo[0]+((lo[1]+midContextTotalElems)//n), (lo[1]+midContextTotalElems)%n)
            #print(f"Iter {iterCount} Lo {lo} Mid {mid} Hi {hi}")

            # Case found
            if matrix[mid[0]][mid[1]] == target:
                #print(f"Found target @ {mid}")
                return True
            # Case discard lhs
            elif target > matrix[mid[0]][mid[1]]:
                #print(f"Target must be to the RIGHT of {mid}")
                if mid[1] == n - 1:
                    lo = (mid[0]+1, 0)
                else:
                    lo = (mid[0], mid[1]+1)
            # Case discard rhs
            else: 
                #print(f"Target must be to the LEFT of {mid}")
                if mid[1] == 0:
                    hi = (mid[0]-1, n-1)
                else:
                    hi = (mid[0],mid[1]-1)
            #print(f"After Iter {iterCount} Lo {lo} Hi {hi}")
            iterCount += 1
        # Case while loop finished and didnt return True
        return False

s = Solution()
print(s.searchMatrix([[1]], 2))
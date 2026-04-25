class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n, iterCount = len(matrix), len(matrix[0]), 1
        lo, hi = (0,0), (m-1, n-1)
        while (not (lo[1] > hi[1] and lo[0] > hi[0])) and (lo[0] <= len(matrix)-1) and (lo[1] <= len(matrix[0])-1) and (hi[0] <= len(matrix)-1) and (hi[1] <= len(matrix[0])-1):
            if iterCount > 10:
                break
            hiSubLo = (hi[0]-lo[0],hi[1]-lo[1])
            print(hiSubLo)
            numElementsBeingConsidered = (hiSubLo[0]+1)*n - ((n-1)-(hiSubLo[1]))
            midContextTotalElems = numElementsBeingConsidered // 2
            print(f" Lo {lo} Hi {hi}")
            print(f"numElementsBeingConsidered {numElementsBeingConsidered}")
            print(f"midContextTotalElems {midContextTotalElems}")
            mid = (lo[0]+((lo[1]+midContextTotalElems)//n), (lo[1]+midContextTotalElems)%n)
            print(f"Iter {iterCount} Lo {lo} Mid {mid} Hi {hi}")
            if matrix[mid[0]][mid[1]] == target:
                print(f"Found target @ {mid}")
                return True
            elif target > matrix[mid[0]][mid[1]]:
                print(f"Target must be to the RIGHT of {mid}")
                if mid[1] == n - 1:
                    lo = (mid[0]+1, 0)
                else:
                    lo = (mid[0], mid[1]+1)
            else: 
                print(f"Target must be to the LEFT of {mid}")
                if mid[1] == 0:
                    hi = (mid[0]-1, n-1)
                else:
                    hi = (mid[0],mid[1]-1)
            print(f"After Iter {iterCount} Lo {lo} Hi {hi}")
            iterCount += 1
        return False
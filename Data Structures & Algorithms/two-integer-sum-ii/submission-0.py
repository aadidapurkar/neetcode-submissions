class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        leftPtr, rightPtr = 0, 1
        # keep leftPtr still until rightPtr reaches end of numbers
        # once that happens incr leftPttr by 1, and then set rightPtr to leftPtr + 1

        while leftPtr < len(numbers)-1:
            print(f"leftPtr {leftPtr} n {numbers[leftPtr]} rightPtr {rightPtr} {numbers[rightPtr]}")

            if numbers[leftPtr] + numbers[rightPtr] == target:
                print(f"\t\t c1")
                return [leftPtr+1, rightPtr+1]
            else:
                print(f"\t\t c2")
                if rightPtr == len(numbers) - 1:
                    leftPtr += 1
                    rightPtr = leftPtr + 1
                else:
                    rightPtr += 1
            


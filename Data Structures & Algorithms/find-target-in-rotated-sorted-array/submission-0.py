# lc 33
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        print(f"Nums {nums} Target {target}")
        inflectionLeftEnd, inflectionRightStart = self.findInflection(nums)
        print(f"inflectionLeftEnd {inflectionLeftEnd} inflectionRightStart {inflectionRightStart}")
        resLHS = self.binSearch(nums[0:inflectionLeftEnd+1], target)
        resRHS = self.binSearch(nums[inflectionRightStart:len(nums)], target)
        resRHSFixedOffset = resRHS + len(nums[0:inflectionLeftEnd+1])
        print(f"Result of searching for {target} in {nums[0:inflectionLeftEnd+1]} - {resLHS}")
        print(f"Result of searching for {target} in {nums[inflectionRightStart:len(nums)]} - {resRHS}")
        if resLHS != -1:
            return resLHS
        elif resRHS != -1:
            return resRHSFixedOffset
        else:
            return -1

    def binSearch(self, nums: list[int], target: int) -> int:
        lo, hi = 0, len(nums)-1
        while lo <= hi:
            mid = lo + ((hi-lo)//2)

            if nums[mid] == target:
                return mid
            elif target > nums[mid]:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1


    def findInflection(self, nums: list[int]) -> tuple[int, int]:
        if len(nums) == 1:
            return (0,0)
        lo, hi, iterCount, n = 0, len(nums)-1, 1, len(nums)
        while lo <= hi:
            fst = nums[0]
            mid = lo + ((hi - lo)//2)
            afterMid = (mid + 1) % n
            #print(f"Iter {iterCount} Lo {lo} Mid {mid} AfterMid {afterMid} Hi {hi}")

            # the inflection point is the point where the next elem is less than mid
            if nums[afterMid] < nums[mid]:
                return (mid, afterMid)
            # if we're to the left of inflect, move lo up
            if nums[mid] >= fst:
                lo = mid + 1
            # if we're to the right of inflect move hi down
            if nums[mid] < fst:
                hi = mid - 1
            #print(f"AFTER Iter {iterCount} Lo {lo} Hi {hi}")
            iterCount += 1
        return -1
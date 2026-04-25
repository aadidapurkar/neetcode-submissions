# lc 153
# i had to use all the hints as the property of using idx 0 to figure out which part of the inflection
# ur in is not straightforward and intuitive
class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        lo, hi, n, iterCount = 0, len(nums)-1, len(nums), 1
        while lo <= hi:
            if iterCount >= 6:
                break
            mid = lo + ((hi-lo)//2)
            print(f"Iter {iterCount} Lo {lo} Mid {mid} Hi {hi}")
            # case mid is first number to lhs of inflection
            if nums[mid] >= nums[0] and nums[(mid+1)%n] <= nums[0]:
                print(f"---if 1")
                return nums[(mid+1)%n]

            # then, mid could either be further to the left of the inflection point
            elif nums[mid] >= nums[0]:
                print(f"---if 2")
                lo = mid + 1
            # or it could be to the right of the inflection point
            elif nums[mid] < nums[0]:
                print(f"---if 3")
                hi = mid
            print(f"End of iter {iterCount} Lo {lo} Hi {hi}")
            iterCount += 1
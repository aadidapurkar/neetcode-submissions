class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map : dict[int, int]= {} # key: val/actual number, val: idx in nums
        for i, num in enumerate(nums):
            requiredRemainder = target - num
            if requiredRemainder in map:
                return [map[requiredRemainder], i]
            map[num] = i
        
            
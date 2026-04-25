from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        d, res = {}, []
        for i, n in enumerate(nums):
            d[n] = i
        print(d)
        for i in range(len(nums)):
            for j in range(len(nums)):
                print(i,j)
                if i != j:
                    remainder = -nums[i] - nums[j]
                    print(f"looking for remainder {remainder} i {i} j {j} ni {nums[i]} nj {nums[j]}")
                    if remainder in d and d[remainder] != i and d[remainder] != j:
                        res.append([nums[i], nums[j], remainder])
        res2 = set()
        for l in res:
            l.sort()
        for l in res:
            res2.add(tuple(l))
        res3 = []
        for t in res2:
            res3.append(list(t))
        return res3
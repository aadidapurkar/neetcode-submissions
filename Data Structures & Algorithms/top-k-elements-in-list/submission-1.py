import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h = []
        d = {}
        for n in nums:
            if n in d:
                d[n] += 1
            else:
                d[n] = 1
        for n, freq in d.items():
            heapq.heappush(h, (-1*freq, n))
        
        res = []
        for _ in range(k):
            freq,num = heapq.heappop(h)
            res.append(num)
        return res  
        
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # can do a linear scan of nums
        # and store frequencies in a hash map
        # we can then instantiate a list of size k
        # we can go through the hash map and then fill that list
        # however when the list is filled, we neeed to kick out the least frequent element

        fq : dict[int, int] = {} # key, num in nums, value: frequency of num
        for n in nums:
            if n in fq:
                fq[n] += 1
            else:
                fq[n] = 1
        
        outL = []
        for key, val in fq.items():
            print(f"n {key} freq{val}")
            outL.append((key,val))
            if len(outL) > k:
                # kick out the smallest freq in outL
                print(f"outL {outL} is full need to kick an elem out")
                lowestFreq = (None, -1, float('inf')) # fst n, snd i in outL, thrd freq
                for i, (n, freq) in enumerate(outL):
                    if freq < lowestFreq[2]:
                        lowestFreq = (n,i,freq)
                print(f"Found lowest freq num in outL {lowestFreq}")
                outL.pop(lowestFreq[1])
        
        res = []
        for n, freq in outL:
            res.append(n)
        return res
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            key = self.parseWordIntoFrozenSetOfFrequencies(s)
            if key in d:
                d[key].append(s)
            else:
                d[key] = [s]
        
        res = []
        for key, value in d.items():
            print(value)
            res.append(value)
        return res
        
    def parseWordIntoFrozenSetOfFrequencies(self, s):
        d = {}
        abet = "qwertyuiopasdfghjklzxcvbnm"
        for c in abet:
            d[c] = 0
        for c in s:
            d[c] += 1
        hashableD = frozenset(d.items())
        return hashableD
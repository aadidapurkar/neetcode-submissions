class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        abet = "abcdefghijklmnopqrstuvwxyz"
        for i,c in enumerate(abet):
            d[c] = i
        ws = set()
        print(d)
        res = {}
        for i,s in enumerate(strs):
            l = []
            for j in range(26):
                l.append((j,0))
            for c in s:
                #print(f" {len(l)} {d[c]}")
                l[d[c]] = (d[c], l[d[c]][1]+1)
            #print(l)
            setRepOfWord = frozenset(l)
            #print(f"i {i} s {s}")
            if setRepOfWord in res:
                res[setRepOfWord].append(i)
            else:
                res[setRepOfWord] = [i]
        res2 = []
        for v in res.values():
            toAppend = []
            for i in v:
                toAppend.append(strs[i])
            res2.append(toAppend)
        #print(res.values())
        return res2
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        for c in s:
            if c in d:
                d[c] += 1
            else:
                d[c] = 1
        for c in t:
            if c in d:
                d[c] -= 1
                if d[c] == 0:
                    d.pop(c)
            else:
                return False
        if len(d) == 0:
            return True
        else:
            return False
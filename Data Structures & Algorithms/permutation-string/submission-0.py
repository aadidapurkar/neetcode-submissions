class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # create a hash map out of s1
        # for each letter in s1, it's going to be a key in the hash map, and the value is # occurences 
        map : dict[str, int]= {}
        for c in s1:
            if c in map:
                map[c] += 1
            else:
                map[c] = 1
        print(map)

        
        # these will give us the indexes of the start and end of the window
        leftPtr, rightPtr = 0, len(s1)-1
        res = False
        while rightPtr < len(s2):
            substringConsideration = s2[leftPtr:rightPtr+1]
            print(substringConsideration)
            leftPtr += 1
            rightPtr += 1
            mapCopy = map.copy()
            for c in substringConsideration:
                if c in mapCopy:
                    mapCopy[c] -= 1
            foundSol = True
            for c, n in mapCopy.items():
                if n != 0:
                    foundSol = False
                    break
            if foundSol is True:
                res = True
        return res
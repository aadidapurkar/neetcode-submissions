class Solution:
    def isPalindrome(self, s: str) -> bool:
        leftPtr = 0
        s = s.lower()
        parsedS = ""
        for c in s:
            if c in "qwertyuiopasdfghjklzxcvbnm0123456789":
                parsedS += c
        if len(parsedS) % 2 == 1:
            l = list(parsedS)
            l.pop(len(l)//2)
            parsedS = ''.join(l)
        rightPtr = len(parsedS) - 1
        
        while leftPtr < rightPtr:
            print(parsedS[leftPtr], parsedS[rightPtr])
            if parsedS[leftPtr] == parsedS[rightPtr]:
                leftPtr += 1
                rightPtr -= 1
            else:
                return False
        return True
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        maxL = 0
        maxCount = 0 # Track the most frequent char in the CURRENT window
        leftPtr = 0
        
        for rightPtr in range(len(s)):
            # 1. Update the count for the new character
            char = s[rightPtr]
            count[char] = 1 + count.get(char, 0)
            
            # 2. Update maxCount (most frequent char in current window)
            maxCount = max(maxCount, count[char])
            
            # 3. If window is invalid (chars to replace > k), shrink from left
            # Window size = (rightPtr - leftPtr + 1)
            while (rightPtr - leftPtr + 1) - maxCount > k:
                count[s[leftPtr]] -= 1
                leftPtr += 1
            
            # 4. Update the global maximum length
            maxL = max(maxL, rightPtr - leftPtr + 1)
            
        return maxL
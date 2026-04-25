class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # time complexity: O(s+t)
        # space complexity: O(1)

        # make a dictionary where keys are chars in alphabet, values are ints represent n.o occurences
        dict = {}
        alphabet = "qwertyuiopasdfghjklzxcvbnm"
        for char in alphabet:
            dict[char] = 0
        
        # populate the occcurences of each char with either one s/t
        for char in s:
            dict[char] += 1
        
        # then decrement the dictionary based on occurences in t
        for char in t:
            dict[char] -= 1
        
        # if all the values in the dict are 0, then its an anagram

        for char in alphabet:
            if dict[char] != 0:
                return False # early termination

        return True

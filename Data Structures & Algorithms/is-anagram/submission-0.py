class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        counts = {}
        for val in s:
            counts[val] = counts.get(val, 0) + 1

        counts2 = {}
        for val2 in t:
            counts2[val2] = counts2.get(val2, 0) + 1

        for char in t:
            if char not in counts or counts[char] != counts2[char]:
                return False

        
        return True
        
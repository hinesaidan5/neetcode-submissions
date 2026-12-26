class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        vals = []
        for val in s:
            if val.isalnum():
                vals.append(val.lower())
           
            i += 1

        left = 0
        right = len(vals) - 1

        while left <= right:
            if vals[left] != vals[right]:
                return False
            left += 1
            right -= 1
        
        return True

        
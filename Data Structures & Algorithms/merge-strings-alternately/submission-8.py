class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        left1 = 0
        left2 = 0
        result = []

        while left1 < len(word1) or left2 < len(word2):  
            if left1 < len(word1):                        
                result.append(word1[left1])
                left1 += 1

            if left2 < len(word2):                       
                result.append(word2[left2])
                left2 += 1
      
        word = "".join(result)
        return word

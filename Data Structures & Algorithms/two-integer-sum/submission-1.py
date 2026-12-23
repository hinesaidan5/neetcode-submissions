class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

#Brute force 
       result = []

       for i, num in enumerate(nums):
           for j in range(i+1, len(nums)):
               if num + nums[j] == target:
                   result.append(i)
                   result.append(j)   
     
       return result
        
        


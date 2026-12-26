class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        majority = len(nums) / 2
        maxVal = 0

        vals = {}
        for val in nums:
            vals[val] = vals.get(val, 0) + 1

        
        for val, amount in vals.items():
            if amount > majority:
                maxVal = val

        
        return maxVal
        

        
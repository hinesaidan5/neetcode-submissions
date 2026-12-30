class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        write = 1
        for index in range(1, len(nums)):
            prev = nums[index - 1]
            if nums[index] != prev:
                nums[write] = nums[index]
                write += 1
            prev += 1
        
        return write
        
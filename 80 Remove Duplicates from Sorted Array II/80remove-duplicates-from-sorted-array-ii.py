class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # loop through nums
        curr_number = 0
        curr_count = 0
        windback = 0
        i = 0
        
        for i in range(len(nums)):
            num = nums[i]
            if curr_number == num:
                curr_count += 1
            else:
                curr_number = num
                curr_count = 1
            
            if curr_count >= 3:
                windback += 1
            
            nums[i - windback] = num
        
        return len(nums) - windback

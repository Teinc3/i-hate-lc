class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        lptr = rptr = 0
        while rptr < len(nums):
            l_el = nums[lptr]
            r_el = nums[rptr]

            if r_el == l_el:
                rptr += 1
                continue
            
            lptr += 1
            nums[lptr] = r_el
        
        return lptr + 1

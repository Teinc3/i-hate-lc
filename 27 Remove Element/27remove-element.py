class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        lptr = 0
        rptr = len(nums) - 1
        while lptr <= rptr:
            r_el = nums[rptr]
            if r_el == val:
                rptr -= 1
                continue
            
            # r_el can swap with an l_el
            while (l_el := nums[lptr]) != val:
                lptr += 1
                if lptr > rptr:
                    return lptr
            
            nums[lptr] = r_el
            rptr -= 1

        return lptr
            
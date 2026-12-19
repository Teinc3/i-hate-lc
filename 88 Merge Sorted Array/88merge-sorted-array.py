class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        p1 = m - 1
        p2 = n - 1
        w = m + n - 1

        while p2 >= 0:
            num2 = nums2[p2]
            if p1 < 0 or num2 >= nums1[p1]:
                nums1[w] = num2
                p2 -= 1
            else:
                nums1[w] = nums1[p1]
                p1 -= 1
            w -= 1
        
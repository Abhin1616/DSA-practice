class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i = m - 1
        j = n - 1
        slot = m + n - 1
        while j >= 0:
            if i < 0 or nums2[j] >= nums1[i]:
                nums1[slot] = nums2[j]
                j -= 1
            else:
                nums1[slot] = nums1[i]
                i -= 1
            slot -= 1
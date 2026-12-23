class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        if val not in nums:
            return len(nums)
        a=0
        for b in range(1,len(nums)):
            if nums[a]!=val:
                a+=1
            elif nums[a]==val and nums[b]!=val:
                nums[a]=nums[b]
                nums[b]=val
                a+=1
        return a
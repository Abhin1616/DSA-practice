class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashMap = {}
        for index,value in enumerate(nums):
            if (target-value) not in hashMap:
                hashMap[value]=index
            else:
                return [hashMap[target-value],index]
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counter=0
        ans=0
        for num in nums:
            if counter==0:
                ans=num
            if num == ans:
                counter+=1
            else:
                counter-=1
        return ans
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        if not nums:
            return None
        tree=TreeNode()
        mid=(len(nums)-1)//2
        tree.val=nums[mid]
        left=nums[:mid]
        right=nums[mid+1:]
        tree.left=self.sortedArrayToBST(left)
        tree.right=self.sortedArrayToBST(right)
        
        return tree

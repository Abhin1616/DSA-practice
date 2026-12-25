var sortedArrayToBST = function(nums) {

    if(nums.length==0){
        return null;
    }
    const tree= new TreeNode();
    const mid=Math.floor((nums.length-1)/2);
    tree.val=nums[mid];
    const left=nums.slice(0,mid);
    const right=nums.slice(mid+1);
    tree.left=sortedArrayToBST(left);
    tree.right=sortedArrayToBST(right);
    return tree;


};
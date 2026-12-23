var removeElement = function(nums, val) {
    if (!nums.includes(val)){
        return nums.length;
    }
    let i=0
    for(let j=1; j<nums.length; j++){
        if(nums[i]!=val){
            i++;
        }else if(nums[i]==val && nums[j]!=val){
            nums[i]=nums[j];
            i++
            nums[j]=val;
        }
    }
    return i;
};
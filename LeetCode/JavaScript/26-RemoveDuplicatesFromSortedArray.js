var removeDuplicates = function(nums) {
    let a=0
    for(let b=1; b<nums.length;b++){
        if(nums[a]!=nums[b]){
            a++;
            nums[a]=nums[b];
        }
    }
    return a+1;
};

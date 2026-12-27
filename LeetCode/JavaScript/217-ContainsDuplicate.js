var containsDuplicate = function(nums) {
    const box= new Set();
    for(const num of nums){
        if(box.has(num)){
            return true;
        }
        box.add(num);
    }
    return false;
};
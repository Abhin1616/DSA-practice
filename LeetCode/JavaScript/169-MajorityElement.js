var majorityElement = function(nums) {
    let counter=0,ans=0;
    for(const num of nums){
        if(counter==0)ans=num;
        num==ans?counter++:counter--;
    }
    return ans
};
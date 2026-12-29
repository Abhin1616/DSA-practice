var containsNearbyDuplicate = function (nums, k) {
    const hashMap = new Map();
    for (let i = 0; i < nums.length; i++) {
        if (hashMap.has(nums[i])) {
            if (Math.abs(hashMap.get(nums[i]) - i) <= k) {
                return true;
            }
        }
        hashMap.set(nums[i], i);
    }
    return false;
};
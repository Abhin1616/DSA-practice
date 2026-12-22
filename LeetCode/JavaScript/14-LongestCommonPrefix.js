var longestCommonPrefix = function(strs) {
    let substr="";
    const shortest = strs.reduce((a, b) => (a.length <= b.length ? a : b));

    for(let i = 0; i < shortest.length; i++){
        for(const word of strs){
            if(shortest[i]!=word[i]){
                return substr;
            }
        }
        substr+=shortest[i];
    }
    return substr;
};
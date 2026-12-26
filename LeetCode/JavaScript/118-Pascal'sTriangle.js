var generate = function(numRows) {
    const pascalsTriangle=[];
    for(let i=1; i<=numRows; i++){
        const temp=[];
        const prev=pascalsTriangle.at(-1);
        for(let j=0; j<i; j++){
            if(j==0||j==i-1){
                temp[j]=1;
            }else{
                temp[j]=prev[j-1]+prev[j];
            }
        }
        pascalsTriangle.push(temp);
    }
    return pascalsTriangle;
};
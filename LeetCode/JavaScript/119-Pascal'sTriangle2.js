var getRow = function(rowIndex) {
    let pascalRow=[];
    for(let i=0; i<=rowIndex+1; i++){
        const temp=[];
        for(let j=0; j<i; j++){
            if(j==0||j==i-1){
                temp[j]=1;
            }else{
                temp[j]=pascalRow[j-1]+pascalRow[j];
            }
        }
        pascalRow=temp;
    }
    return pascalRow;
};
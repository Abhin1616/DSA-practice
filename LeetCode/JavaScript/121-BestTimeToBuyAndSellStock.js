var maxProfit = function(prices) {
    let i=0;
    let profit=0;
    for(let j=1; j<prices.length; j++){
        if(prices[j]<prices[i]){
            i=j;
        }else{
            if(prices[j]-prices[i]>profit){
                profit=prices[j]-prices[i];
            }
        }
    }
    return profit;
};
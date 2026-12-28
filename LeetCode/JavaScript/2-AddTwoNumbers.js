var addTwoNumbers = function(l1, l2) {
    let carry=0
    const head=new ListNode(0);
    let l3=head;
    while(l1 || l2 || carry){
        const v1=l1?l1.val:0;
        const v2=l2?l2.val:0;
        let result=v1+v2+carry;
        carry=Math.floor(result/10)
        l3.next= new ListNode(result%10);
        l3=l3.next
        if(l1)l1=l1.next
        if(l2)l2=l2.next

    }
    return head.next
};
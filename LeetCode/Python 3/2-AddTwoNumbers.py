class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:

        def checker(v1,v2,c):
            result = v1+v2+c
            carry=0
            if result > 9:
                result%=10
                carry+=1
            return result,carry
        head=ListNode(0)
        l3=head
        carry=0
        while(l1 or l2 or carry):
            val1= l1.val if l1 else 0 
            val2= l2.val if l2 else 0
            result,carry=checker(val1,val2,carry)
            l3.next=ListNode(result)
            l3=l3.next
            if l1: l1=l1.next
            if l2: l2=l2.next
        return head.next
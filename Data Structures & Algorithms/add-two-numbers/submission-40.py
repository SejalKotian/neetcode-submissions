# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #1->7->8
        #6->4->9
        #8->2->1->8
        #need to see how we can store carry forwards
        l1_curr=l1
        l2_curr=l2
        sum=0
        dummy= ListNode(0, next=None)
        output=dummy
        carry=0
        while l1_curr or l2_curr:
            if not l1_curr:
                l1_curr= ListNode(0, next=None)
            if not l2_curr:
                l2_curr=ListNode(0, next=None)
            temp = l1_curr.val +l2_curr.val +carry
            # print('temp',temp)
            if temp>=10:
                rem=temp%10
                output.next= ListNode(rem, next=None)
                # print('output',output.next.val)
                carry= int((temp-rem)//10)
                # print('carry', carry)
            else:
                carry=0
                output.next=ListNode(temp, next=None)
                # print('output',output.next.val)
            output=output.next
            l1_curr=l1_curr.next
            l2_curr=l2_curr.next

        if carry>=1:
            output.next= ListNode(carry, next=None)
        return dummy.next


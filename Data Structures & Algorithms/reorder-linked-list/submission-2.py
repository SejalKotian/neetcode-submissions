# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #nth form end
        #nth from beg
        #fixed distance between pointer 
        #nah this will o(n2) for going through each na dn implementing fixed pointers

        #use the fast and slow pointer to find middle
        #reverse the second half
        #join the two lists

        #find middle
        if not head:
            return
        slow=head
        fast=head.next

        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        #disconnect two lists in place
        second=slow.next
        slow.next=None

        #reverse second half
        prev=None
        curr=second
        while curr:
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node
        second=prev


        #second is reversed
        #now join
        first=head
        while second:
            temp1=first.next
            temp2=second.next
            first.next=second
            second.next=temp1

            first=temp1
            second=temp2





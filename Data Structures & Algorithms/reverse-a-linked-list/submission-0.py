# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #reverse a singly linked list
        #0---->1---->2---->3
        #head
        #0<----1<----2<----3
        #0<-1<-2<-3

        curr=head
        prev=None
        while curr:
            next_node= curr.next
            curr.next=prev
            prev=curr
            curr=next_node
        head=prev

        return head
        


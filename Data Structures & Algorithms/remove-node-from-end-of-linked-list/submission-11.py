# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #first find the nth node from the end
        #fixed gap between pointers

        if head is None:
            return
        if head.next is None and n==1:
            return
        dummy= ListNode(0,next=head)
        slow= dummy
        fast= head

        for i in range(n):
            fast=fast.next

        while fast:
            fast=fast.next
            slow=slow.next

        #slow is at n-1th node from end
        slow.next=slow.next.next

        return dummy.next

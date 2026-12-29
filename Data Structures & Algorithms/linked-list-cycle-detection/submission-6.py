# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #slow pointer, fast pointer
        #slow and fast pointer will eventually meet if it is cyclical otherwise they won't

        if head is None or head.next is None:
            return False

        
        slow=head
        fast=head.next
        while fast and fast.next:
            if slow==fast:
                return True
            slow=slow.next
            fast=fast.next.next

        return False
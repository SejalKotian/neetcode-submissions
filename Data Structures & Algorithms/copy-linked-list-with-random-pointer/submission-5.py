
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #LET'S do brute force in O(n2)
        #copy the orignal list
        #establish connections of 'random' by traversing the same number of steps
        dummy = Node(0, next=None, random=None)

        curr_org = head
        curr_copy = dummy

        hashmap={}

        while curr_org:
            curr_copy.next = Node(curr_org.val)
            hashmap[curr_org]=curr_copy.next


            curr_org = curr_org.next
            curr_copy = curr_copy.next


        #now we need to copy random pointer

        curr_org = head
        curr_copy = dummy.next

        while curr_org:

            if curr_org.random is not None:

                curr_copy.random = hashmap[curr_org.random]


            curr_org = curr_org.next
            curr_copy = curr_copy.next

        return dummy.next

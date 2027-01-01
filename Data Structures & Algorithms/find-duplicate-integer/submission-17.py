class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #treat the array like a linked list and detect cycle using slow and fast pointers
         
        slow=0
        fast=0
        while True: #since there is always one repeated integer this condition will have to be met
            slow=nums[slow]
            fast=nums[nums[fast]]
            if slow==fast:
                break

        #point of meeting is slow

        #is the point of nmeeting the duplicate?
        second_slow=0
        while slow!=second_slow:
            slow=nums[slow]
            second_slow=nums[second_slow]

        return second_slow

        
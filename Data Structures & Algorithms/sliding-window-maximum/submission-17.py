from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #using deque to solve this 
        #[1,2,1,0,4,2,6]
        #if we want max elet then we need monotnically decreasing queue
        deq = deque()
        result=[]
        for i in range(len(nums)):
            while deq and deq[0]<=i-k:
                deq.popleft()
            while deq and nums[deq[-1]]<nums[i]:
                deq.pop()
            deq.append(i)
            if i>=k-1:
                result.append(nums[deq[0]])


        return result
            
class Solution:
    def trap(self, height: List[int]) -> int:
        #need to track the highest on both sides
        left=0
        right=len(height)-1
        leftmax=height[left]
        rightmax = height[right]
        totwater=0
        while (left<right):
            if leftmax<rightmax:
                left+=1
                leftmax= max(leftmax, height[left])
                totwater += leftmax-height[left]

            elif leftmax>=rightmax:
                right-=1
                rightmax= max(rightmax, height[right])
                totwater += rightmax-height[right]
            
        return totwater
        #THIS TAKES O(N) TIME AND O(1) SPACE
            
        

class Solution:
    def trap(self, height: List[int]) -> int:
        #need to track the highest on both sides
        max_left =[0]*len(height)
        max_right=[0]*len(height)
        water_level=[0]*len(height)
        for i in range(1,len(height)):
            max_left[i]= max(height[i-1], max_left[i-1])

        for i in range(len(height)-2,-1,-1):
            max_right[i]=max(height[i+1], max_right[i+1])

        for i in range(len(height)):
            water_level[i] = max(0,min(max_right[i],max_left[i]) - height[i])

        return sum(i for i in water_level)
        #time o(n)
        #space o(n)


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # two pointer
        # keep a track of products multipled before that number and after

        #let's start with left multiplier
        left=[1]*len(nums)
        left[0]=nums[0]
        for i in range(1,len(nums)):
            left[i]=nums[i]*left[i-1]
        
        right=[1]*len(nums)
        right[-1]=nums[-1]

        for i in range(len(nums)-2,-1,-1):
            right[i]=nums[i]*right[i+1]

        res=[1]*len(nums)
        res[0]=right[1]
        res[-1]=left[(len(nums)-2)]

        for i in range(1,len(nums)-1):
            res[i]=left[i-1]*right[i+1]

        return res

        # [1,2,4,6]
        #left = [1,2,8,48]
        #right =[48,48,24,6]
        #left--*right++
        #res =[48,24,12,8]
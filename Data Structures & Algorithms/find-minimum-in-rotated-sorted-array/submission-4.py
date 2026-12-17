class Solution:
    def findMin(self, nums: List[int]) -> int:
        #[1,2,3,4,5,6] m<r
        #[2,3,4,5,6,1]
        #[3,4,5,6,1,2]
        #[4,5,6,1,2,3]
        #[5,6,1,2,3,4] m <r
        #[6,1,2,3,4,5] m<r

        # if r<mid -->our deflection point is in the right segment
        # if r>mid 
        #     if r>mid and r>l our deflection point is in the left segment
        #     if r>mid and r<l our deflection point is in the right segment
            
        left=0
        right = len(nums)-1
        while (left<right):
            mid = left + (right-left)//2
            if nums[mid]<nums[right]:
                right=mid
            else:
                left=mid+1

        return nums[left]
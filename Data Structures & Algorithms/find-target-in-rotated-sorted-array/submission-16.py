class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [1,2,3,4,5,6] #m<r
        # [2,3,4,5,6,1] #m>r #min on right
        # [3,4,5,6,1,2] #m>r #min on right
        # [4,5,6,1,2,3] #m>r #min on right
        # [5,6,1,2,3,4] #m<r
        # [6,1,2,3,4,5] #m<r

        left=0
        right=len(nums)-1
        #to find index of pivot
        while (left<right):
            mid = left + (right-left)//2
            if nums[mid]<nums[right]:
                right = mid
            else:
                left = mid+1

        #the pivotal index is left
        #now left-1 is max and left is min in the array
        #now we need to search in both the segments seperately
        #seasrching in left segment

        aleft =0
        aright =left-1
        while (aleft<=aright):
            amid= aleft+(aright-aleft)//2
            if nums[amid]==target:
                return amid
            elif nums[amid]>target:
                aright = amid-1
            else:
                aleft=amid+1


        bleft =left
        bright =len(nums)-1
        while (bleft<=bright):
            bmid= bleft+(bright-bleft)//2
            if nums[bmid]==target:
                return bmid
            elif nums[bmid]>target:
                bright = bmid-1
            else:
                bleft=bmid+1
                

        return -1

        
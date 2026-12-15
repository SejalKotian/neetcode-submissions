class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #after sorting nums = [-4,-1,-1,0,1,2]
        #essentally fidning nums[i]+nums[j]=-nums[k](target)

        sorted_nums = sorted(nums)
        result=set()
        for i in range(len(sorted_nums)-2):
            if sorted_nums[i]>0:
                break
            target=-1*sorted_nums[i]
            left=i+1
            right = len(sorted_nums)-1
            while (left<right):
                if sorted_nums[left]+sorted_nums[right]==target:
                    result.add((sorted_nums[left],sorted_nums[right], sorted_nums[i]))
                    left+=1
                    right-=1
                elif sorted_nums[left]+sorted_nums[right]>target:
                    right-=1
                elif sorted_nums[left]+sorted_nums[right]<target:
                    left+=1

        return [list(t) for t in result]
                    
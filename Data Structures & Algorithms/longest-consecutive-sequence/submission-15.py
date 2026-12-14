class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        sorted_nums= list(sorted(set(nums)))
        #set scrambles the order so first set then sort
        #two pointer method to store length
        #[2,3,4,4,5,10,20]
        #[2,3,4,5,10,11,12,13,14,15,16,20]
        #[-1,0]
        length=1
        max_length=1
        for i in range(1,len(sorted_nums)):
            if sorted_nums[i]==sorted_nums[i-1]+1:
                length+=1
            else:
                length=1
            if length>=max_length:
                max_length=length

        return max_length



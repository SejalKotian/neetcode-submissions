class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        sorted_nums= list(sorted(set(nums)))
        #two pointer method to store length
        #[2,3,4,4,5,10,20]
        #[2,3,4,5,10,11,12,13,14,15,16,20]
        #[-1,0]
        length=1
        max_length=1
        left=0
        right=0
        for i in range(1,len(sorted_nums)):
            if sorted_nums[i]==sorted_nums[i-1]+1:
                length+=1
            else:
                left=i
                length=1
            if length>=max_length:
                max_length=length

        return max_length



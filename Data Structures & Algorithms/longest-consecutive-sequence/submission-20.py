class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums)==0:
            return 0
        set_num= set(nums)
        #set scrambles the order so first set then sort
        #two pointer method to store length
        #[2,3,4,4,5,10,20]
        #[2,3,4,5,10,11,12,13,14,15,16,20]
        #[-1,0]
        length=1
        max_length=1
        for num in set_num:
            if num-1 not in set_num:
                start=num
                length=1
                i=1
                while (num+i) in set_num:
                    length+=1
                    i+=1
                if length>=max_length:
                    max_length=length

        return max_length


        #but sorting is the bottleneck here since even tho the algo is right
        #sorting takes o(nlogn) and it is what is dragging the time comp down
        # think how we can only use hash set without sorting
        #keep checking if num+1, num+2, etc are in the set and extend the length as far as possible
        #looking up a set is O(1)



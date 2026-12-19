class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #median value of two sorted arrays
        #create one sorted array
        for num in nums1:
            nums2.append(num)

        snums = sorted(nums2)


        n = len(snums)
        if n==1:
            return snums[0]
        if n%2!=0:
            median = snums[n//2]
        else:
            median = (snums[n//2]+snums[n//2-1])/2
        return median
        #this is O(n+m) time we can do better
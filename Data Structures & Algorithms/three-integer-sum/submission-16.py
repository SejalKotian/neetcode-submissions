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
        #because this code always stores middle, smallest, largest it handles duplicates well since al duplicates will appear in the same format


#         Algorithm: Sorting + Two Pointers + Hash Set
# 1. Sort the input array in ascending order.
# 2. Iterate through the array, fixing one element nums[i] at a time.
# 3. Reduce the 3Sum problem to a 2Sum problem by setting target = -nums[i].
# 4. Initialize two pointers, left = i + 1 and right = n - 1.
# 5. While left < right:
#    - If the sum equals the target, store the triplet in a set and move both pointers inward.
#    - If the sum exceeds the target, decrement right to decrease the sum.
#    - If the sum is smaller than the target, increment left to increase the sum.
# 6. Since the array is sorted and i < left < right, identical triplets are always generated in a consistent order. The hash set therefore eliminates duplicates.
# 7. Return the unique triplets as a list of lists.
# Early termination: If nums[i] > 0, break out of the outer loop because all subsequent elements are positive and cannot sum to zero.
# Complexity
# - Time: O(n²) — O(n log n) for sorting and O(n²) for the nested two-pointer traversal.
# - Space: O(n + k) — O(n) for the sorted array and O(k) for storing unique triplets, where k is the number of unique triplets and can be O(n²).
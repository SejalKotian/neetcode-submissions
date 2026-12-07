class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap ={}
        values=[]
        for i, num in enumerate(nums):
            hashmap[num] = i
        
        for i,num in enumerate(nums):
            z = target - num
            if z in hashmap and hashmap[z]!=i:
                return [i,hashmap[z]]

        return []  
#there is only one vlaid pair
#and we need ot reutn the smaller index first
#hence going from left to right and storing the largest idex for right one and calling ti second


# Approach:
# 1. For every number x, find its complement (target - x).
# 2. Use a hashmap {number: index} for O(1) complement lookup
#    instead of searching the entire array.
# 3. Duplicates overwrite previous indices, storing the largest index.
# 4. Traverse left to right and check if the complement exists
#    at a different index.
# 5. Return the pair, with the smaller index first.
#    This works because exactly one valid pair is guaranteed.

# Time: O(n)
# Space: O(n)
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
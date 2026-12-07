class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #CAN USE HASH SET TOO
        hashset=set()
        for num in nums:
            if num in hashset:
                return True
            else:
                hashset.add(num)
        return False
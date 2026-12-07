class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #they shud have same hashmap
        #or
        #after sorting they shud be the same
        if sorted(s)==sorted(t):
            return True
        return False
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #they shud have same hashmap
        #or
        #after sorting they shud be the same
        if len(s)!=len(t):
            return False
        return sorted(s)==sorted(t)
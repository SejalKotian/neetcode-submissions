class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #they shud have same hashmap
        #or
        #after sorting they shud be the same
        #using has hashmap

        hashs, hasht = {},{}
        for i in range(len(s)):
            hashs[s[i]]=1+ hashs.get(s[i],0)

        for i in range(len(t)):
            hasht[t[i]]=1+ hasht.get(t[i],0)
        return hashs==hasht
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #check haspmap of subtring with smaller one
        #the length window fo the subtring will be length of the smaller one

        if len(s2)<len(s1):
            return False

        #creating hashmap of s1:
        hashs1 ={}
        for c in s1:
            if c not in hashs1:
                hashs1[c]=1
            else:
                hashs1[c]+=1
        
        left=0
        right = left + len(s1)

        while (right<=len(s2)):
            hashsubstr ={}
            for c in s2[left:right]:
                if c not in hashsubstr:
                    hashsubstr[c]=1
                else:
                    hashsubstr[c]+=1

            if hashs1==hashsubstr:
                return True

            left+=1
            right+=1
        return False

        

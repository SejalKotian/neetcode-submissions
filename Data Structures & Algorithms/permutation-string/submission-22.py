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
        right = 0
        hashsubstr={}
        while (right<len(s2)):
            if ((right-left)+1)>len(s1):
                hashsubstr[s2[left]]-=1
                if hashsubstr[s2[left]] == 0:
                    del hashsubstr[s2[left]]
                left+=1
            if s2[right] not in hashsubstr:
                    hashsubstr[s2[right]]=1
            else:
                hashsubstr[s2[right]]+=1

            if hashs1==hashsubstr:
                return True
            right+=1
        return False

        

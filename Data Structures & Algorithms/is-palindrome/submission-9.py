class Solution:
    def isPalindrome(self, s: str) -> bool:
        #using two pointers to solve is palindrome
        #slash out all spaces non alpha chars and is case insensitive
        ls = s.lower()
        ps=""
        for c in ls:
            if c.isalnum()==True:
                ps+=c

        left=0
        right=len(ps)-1
        #both even and odd length strings can be palindromes
        while(left<=right):
            if ps[left]!=ps[right]:
                return False
            left+=1
            right-=1

        return True


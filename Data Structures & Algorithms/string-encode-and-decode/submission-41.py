class Solution:

    def encode(self, strs: List[str]) -> str:
        #encode and decode using a delimiter 
        res =""
        for s in strs:
            res += str(len(s)) + "#" + s
            # keep attaching strings with integer first then delimiter then string
        return res

    def decode(self, s: str) -> List[str]:
        res =[]
        i=0
        while i<len(s):
            j=i
            while s[j]!='#':
                j+=1
            #we are finally at the index where the integer ends
            length = int(s[i:j]) # to get the integer number
            res.append(s[j+1:j+1+length])
            # going from the frist digit after # to the length of the string
            i=j+1+length
        return res


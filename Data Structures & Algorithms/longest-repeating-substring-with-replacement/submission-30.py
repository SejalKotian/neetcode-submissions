class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #creating a hash table
        #\[\text{Replacements required} = \text{Window length} - \text{Highest character frequency}\]
        freq ={}
        left=0
        right=1
        max_length=1
        freq[s[left]]=1
        while (right<len(s)):
            if s[right] in freq:
                freq[s[right]]+=1
            else:
                freq[s[right]]=1

            rep= (right-left+1) - (max(freq.values()))

            if rep<=k: #valid
                max_length = max(max_length, (right-left)+1)
                right+=1
            else:
                freq[s[left]]-=1
                left+=1
                right+=1

        return max_length

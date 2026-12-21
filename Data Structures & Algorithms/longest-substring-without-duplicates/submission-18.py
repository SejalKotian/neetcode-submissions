class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        #[xxyxyzza] - longest substring is 3
        #length of longest substring will always be less than equal to number of unique characters in the string(m)

        if len(s)==1:
            return 1
        if s=="":
            return 0
        left=0
        right=1
        seen = set()
        seen.add(s[left])
        max_length=1
        while (right<len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            if s[right] not in seen:
                seen.add(s[right])
            right+=1
            max_length = max(len(seen), max_length)

        return max_length

        pwwkew
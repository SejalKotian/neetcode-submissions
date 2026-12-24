

class Solution:
    def isValid(self, s: str) -> bool:
        #{([{}])} #valid
        #use stack to keep pushing hte open brackets

        #hashmap to map closing brackets to opening brackets
        hmap ={}
        hmap[']'] ='['
        hmap['}'] ='{'
        hmap[')'] ='('
        st= []
        for i in range(len(s)):
            if s[i] in ('(', '{', '['):
                st.append(s[i])
            elif s[i] in ('}',']',')'):
                if st and st[-1] == hmap[s[i]]:
                    st.pop()
                else:
                    return False

        if not st:
            return True
        return False
        
        


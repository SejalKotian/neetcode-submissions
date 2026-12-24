

class Solution:
    def isValid(self, s: str) -> bool:
        #{([{}])} #valid
        #use stack to keep pushing hte open brackets

        #hashmap to map closing brackets to opening brackets

        if len(s)%2!=0:
            return False
        hmap ={}
        hmap[']'] ='['
        hmap['}'] ='{'
        hmap[')'] ='('
        st= []
        for c in s:
            if c in ('(', '{', '['):
                st.append(c)
            elif c in ('}',']',')'):
                if st and st[-1] == hmap[c]:
                    st.pop()
                else:
                    return False

        if not st:
            return True
        return False
        
        


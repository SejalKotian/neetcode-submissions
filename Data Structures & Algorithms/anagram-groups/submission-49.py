class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #to avoid sorting which takes o(nlogn)
        # we can use hash table
        hashtable=defaultdict(list)
        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c) - ord('a')]+=1
            hashtable[tuple(count)].append(s)
        return list(hashtable.values())

        #time complexiity (O(m*n))


#         	                    Sorting approach	Frequency counting approach
            # Input	                "eat"	                "eat"
            # Key	                 "aet"	        (1, 0, 0, 0, 1, ..., 1, ...)
            # Key construction	Sorting characters	Counting character frequencies using an array of size 26
            # Time per string	O(n log n)	         O(n)
            # Total time	O(mn log n)	             O(mn)

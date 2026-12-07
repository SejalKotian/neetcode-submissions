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

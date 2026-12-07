class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #use hashmap
        hashmap= defaultdict(list)
        for s in strs:
            # sorteds=''.join(sorted(s))
            # hashmap[sorteds].append(s)
            hashmap[tuple(sorted(s))].append(s)

        return list(hashmap.values())

  

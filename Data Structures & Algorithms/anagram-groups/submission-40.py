class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #use hashmap
        hashmap= defaultdict(list)
        for s in strs:
            # sorteds=''.join(sorted(s))
            # hashmap[sorteds].append(s)
            hashmap[tuple(sorted(s))].append(s)
#dict keys are supposed to be immmutable hence lists are not allowed
        return list(hashmap.values())

        #time complexity: O(m*nlogn)

  

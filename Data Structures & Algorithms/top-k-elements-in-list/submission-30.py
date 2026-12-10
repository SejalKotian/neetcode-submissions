class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #using hashmap
        hashmap={}
        for num in nums:
            hashmap[num] = 1+ hashmap.get(num,0)

        result=[]
        for key,value in sorted(hashmap.items(), key=lambda item:item[1], reverse=True)[:k]:
            result.append(key)


        return result
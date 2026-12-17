class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #try all values from 1 to max(piles)/hour as the rate and find the one that meets teh criteria <=h hours and is the minimum
        result=[]
        if len(piles)==1:
            if piles[0]>=h:
                return math.ceil(piles[0]/h)
        m = max(piles)
        min_k=m
        left=1
        right=m-1
        while(left<=right):
            mid= left + (right-left)//2
            totalhours=0
            for j in range(len(piles)):
                totalhours+= math.ceil(piles[j]/mid)
            if totalhours<=h:
                min_k=min(mid,min_k)
                right = mid-1
            else:
                left = mid+1
        result=min_k
        return result

        #failing because we are doing o(nm) when m is large we reach tle
        #hence o(nlogm)
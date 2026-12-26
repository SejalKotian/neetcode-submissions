class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #[30,38,30,36,35,40,28]
        #[0,1,2,3,4,5,6]
        #[5,2,3,4,0,6]

        result=[]
        output=[0]*len(temperatures)
        for i in range(len(temperatures)):
            while(result and temperatures[i]>temperatures[result[-1]]):
                index = result.pop()
                diff = i-index
                output[index]=diff
            result.append(i)

            #[30,38,30,36,35,40,28]
                

        return output



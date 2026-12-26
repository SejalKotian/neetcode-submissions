class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #[30,38,30,36,35,40,28]
        #[0,1,2,3,4,5,6]
        #[5,2,3,4,0,6]

        result=[]
        diffres={}
        for i in range(len(temperatures)):
            while(result and temperatures[i]>temperatures[result[-1]]):
                index = result.pop()
                diff = i-index
                diffres[index]=diff
            result.append(i)

            #[30,38,30,36,35,40,28]
        output=[]
        for i in range(len(temperatures)):
            if i not in diffres:
                diffres[i]=0
            output.append(diffres[i])
                

        return output



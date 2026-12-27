class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack=[]
        mapped_speed = dict(zip(position, speed))    
        position.sort(reverse=True)
        
        for i in range(len(position)):
            time=(target-position[i])/mapped_speed[position[i]]
            if (not stack or time > stack[-1]):
                stack.append(time)

        return len(stack)

        #7,4,1,0
        #1,2,2,1
        #3,3,4.5,10

        #[4,2,0]
        #[1,3,2]
        #[6,2.66, 5]

        #apparently when they fleet they go at teh speed of the car ahead not the car behind so they will reach in time of the car ahead 
        # so i need to pop the one entered fir


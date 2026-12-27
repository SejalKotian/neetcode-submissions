class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        #can do without stack too lol
        #optimizing space
        mapped_speed = dict(zip(position, speed))    
        position.sort(reverse=True)
        last_time=0
        fleets = 0
        for i in range(len(position)):
            time=(target-position[i])/mapped_speed[position[i]]
            if time > last_time:
                last_time=time
                fleets+=1

        return fleets

        #7,4,1,0
        #1,2,2,1
        #3,3,4.5,10

        #[4,2,0]
        #[1,3,2]
        #[6,2.66, 5]

        #apparently when they fleet they go at teh speed of the car ahead not the car behind so they will reach in time of the car ahead 
        # so i need to pop the one entered fir


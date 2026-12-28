class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        #[7,1,7,2,2,4]
        #[7x1, 1x1, 7x1, 2x1, 2x1, 4x1]
        #[7, 1, 7, 2,2,4] #vertical
        #[1x1, 2x1, 2x1, 2x2, 2x2, 2x3, 2x4] #horizontal
        # left curr, right
        # min(max(left, right), curr)
        # min(7, 1)-->1
        # min(max(1,2), 7) --> 2
        # min(max(2,2),2)-->2
        # --.2
        # min(max(2,0)),4) -->2
        # -->need to track longest same height (max height)

        #basically 
        stack=[]
        max_area=0

        for i, h in enumerate(heights + [0]):
            start = i

            while stack and stack[-1][1] > h:
                index, height = stack.pop()

                area = height * (i - index)
                max_area = max(area, max_area)

                start = index

            stack.append((start, h))


        return max_area
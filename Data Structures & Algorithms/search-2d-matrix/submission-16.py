class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #binary search in ech row
        #O(m*logn) or #O(r*log(c))
        rows = len(matrix)
        cols = len(matrix[0]) if rows > 0 else 0
        top=0
        bottom = rows-1
        r = -1
        while (top<=bottom):
            mid = top + (bottom-top)//2
            if matrix[mid][0]<= target <= matrix[mid][-1]:
                r = mid
                break
            elif matrix[mid][0]>target:
                bottom=mid-1
            elif matrix[mid][-1]<target: #this was a good one
                top = mid+1

        if r==-1:
            return False
        left = 0
        right = cols-1
        while (left<=right):
            mid = left + (right-left)//2
            if matrix[r][mid]==target:
                return True
            elif matrix[r][mid]>target:
                right = mid -1 
            elif matrix[r][mid]<target:
                left = mid+1

        return False


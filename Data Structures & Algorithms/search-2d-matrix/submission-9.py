class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #binary search in ech row
        #O(m*logn) or #O(r*log(c))
        rows = len(matrix)
        cols = len(matrix[0]) if rows > 0 else 0
        for r in range(rows):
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


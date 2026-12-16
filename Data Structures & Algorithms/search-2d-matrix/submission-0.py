class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        low=0
        high=len(matrix)*len(matrix[0])-1
        while low<=high:
            midi=((low+high)//2)//len(matrix[0])
            midj=((low+high)//2)%(len(matrix[0]))
            if matrix[midi][midj]>target:
                high=(low+high)//2-1
            elif matrix[midi][midj]<target:
                low=(low+high)//2+1
            else:
                return True
        return False

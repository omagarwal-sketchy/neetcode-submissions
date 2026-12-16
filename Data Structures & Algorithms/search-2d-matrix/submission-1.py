class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        low=0
        high=rows*cols-1
        while low<=high:
            midi=((low+high)//2)//cols
            midj=((low+high)//2)%cols
            if matrix[midi][midj]>target:
                high=(low+high)//2-1
            elif matrix[midi][midj]<target:
                low=(low+high)//2+1
            else:
                return True
        return False

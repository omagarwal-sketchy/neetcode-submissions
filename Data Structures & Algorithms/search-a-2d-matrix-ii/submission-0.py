class Solution:
    def searcharray(self,arr,target):
        low=0
        high=len(arr)-1
        while low<=high:
            mid=low+(high-low)//2
            if arr[mid]<target:
                low=mid+1
            elif arr[mid]>target:
                high=mid-1
            else:
                return True
        return False
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in matrix:
            if self.searcharray(i,target) == False:
                continue
            else:
                return True
        return False
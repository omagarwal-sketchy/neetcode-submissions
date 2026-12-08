class Solution:
    def mySqrt(self, x: int) -> int:
        low,high=0,x//2
        res=0
        if x==1:
            return 1
        if x==0:
            return 0
        while low<=high:
            mid=low+(high-low)//2
            if mid*mid==x:
                return mid
            if mid*mid<x:
                low=mid+1
                res=mid
            else:
                high=mid-1
        return res

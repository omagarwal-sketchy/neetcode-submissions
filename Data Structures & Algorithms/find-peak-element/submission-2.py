class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        low,high=0,len(nums)-1
        if len(nums)==1:
            return 0
        while low<=high:
            mid=low+(high-low)//2
            if high-low==1:
                if nums[low]>nums[high]:
                    return low
                else:
                    return high
            if mid==0 and nums[mid]>nums[mid+1]:
                return mid
            elif mid==len(nums)-1 and nums[mid]>nums[mid-1]:
                return mid
            if nums[mid-1]<nums[mid]>nums[mid+1]:
                return mid
            if nums[mid+1]>nums[mid] and nums[mid]>nums[mid-1]:
                low=mid+1
            else:
                high=mid-1
        return mid
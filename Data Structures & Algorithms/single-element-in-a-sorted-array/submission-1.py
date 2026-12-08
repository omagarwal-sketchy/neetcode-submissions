class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        low,high=1,len(nums)-2
        if len(nums)==1:
            return nums[0]
        if len(nums)==2:
            return min(nums[0],nums[1])
        if nums[0]!=nums[1]:
            return nums[0]
        if nums[len(nums)-2]!=nums[len(nums)-1]:
            return nums[len(nums)-1]
        while low<=high:
            mid=low+(high-low)//2
            if nums[mid-1]==nums[mid]:
                if mid%2==0:
                    high=mid-1
                else:
                    low=mid+1
            elif nums[mid+1]==nums[mid]:
                if mid%2==0:
                    low=mid+1
                else:
                    high=mid-1
            else:
                return nums[mid]
        return nums[mid]     
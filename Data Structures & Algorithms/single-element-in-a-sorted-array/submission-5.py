class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        low,high=0,len(nums)-1
        while low<=high:
            mid=low+(high-low)//2
            if (mid<1 or nums[mid-1]!=nums[mid]) and (mid+1>=len(nums) or nums[mid+1]!=nums[mid]):
                return nums[mid]
            if nums[mid-1]==nums[mid]:
                leftsize=mid-1
            else:
                leftsize=mid
            if leftsize%2==1:
                high=mid-1
            else:
                low=mid+1
            



class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        low=0
        high=len(nums)-1
        f=len(nums)
        while low<=high:
            mid=low+(high-low)//2
            if target>nums[mid]:
                low=mid+1
            else:
                f=mid
                high=mid-1
        
        low=0
        high=len(nums)-1
        l=len(nums)
        while low<=high:
            mid=low+(high-low)//2
            if target>=nums[mid]:
                l=mid
                low=mid+1
            else:
                high=mid-1
        if target not in nums:
            return [-1,-1]
        return [f,l]

        

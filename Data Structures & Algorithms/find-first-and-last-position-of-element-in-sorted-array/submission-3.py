class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        low=0
        high=len(nums)-1
        first=-1
        while low<=high:
            mid=low+(high-low)//2
            if target>nums[mid]:
                low=mid+1
            else:
                if nums[mid]==target:
                    first=mid
                high=mid-1
        
        low=0
        high=len(nums)-1
        last=-1
        while low<=high:
            mid=low+(high-low)//2
            if target>=nums[mid]:
                if nums[mid]==target:
                    last=mid
                low=mid+1
            else:
                high=mid-1
        return [first,last]

        

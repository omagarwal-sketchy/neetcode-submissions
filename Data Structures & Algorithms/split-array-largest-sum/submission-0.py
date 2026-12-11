class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        low=nums[0]
        high=sum(nums)
        res=high
        while low<=high:
            mid=low+(high-low)//2
            add=0
            tempk=0
            i=0
            while i<len(nums):
                if nums[i]>mid:
                    break
                elif add+nums[i]<=mid:
                    add+=nums[i]
                else:
                    add=nums[i]
                    tempk+=1
                i+=1
            if i<len(nums) and nums[i]>mid:
                low=mid+1
                continue
            tempk+=1
            if tempk<=k:
                high=mid-1
                res=mid
            elif tempk>k:
                low=mid+1
        return res
class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        low=max(nums)
        high=sum(nums)
        res=high
        while low<=high:
            mid=low+(high-low)//2
            add=0
            tempk=0
            i=0
            for i in nums:
                if add+i<=mid:
                    add+=i
                else:
                    add=i
                    tempk+=1
            tempk+=1
            if tempk<=k:
                high=mid-1
                res=mid
            else:
                low=mid+1
        return res      
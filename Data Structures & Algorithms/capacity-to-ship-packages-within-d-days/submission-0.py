class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low=max(weights)
        high=0
        for i in weights:
            high+=i
        currweight=0
        res=high

        while low<=high:
            mid=low+(high-low)//2
            currdays=0
            currweight=0
            for i in weights:
                if currweight+i<=mid:
                    currweight+=i
                else:
                    currweight=i
                    currdays+=1
            currdays+=1
            if currdays>days:
                low=mid+1
            else:
                high=mid-1
                res=min(res,mid)
        return res
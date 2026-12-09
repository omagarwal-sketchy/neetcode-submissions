class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low=1
        high=max(piles)
        ans=high
        hours=0
        while low<=high:
            mid=low+(high-low)//2
            if mid==0:
                return ans
            for i in piles:
                if i%mid==0:
                    hours+=((i//mid))
                else:
                    hours+=((i//mid)+1)
            if hours>h:
                low=mid+1
            else:
                high=mid-1
                ans=min(ans,mid)
            hours=0
        return ans
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        i=0
        j=0
        l1=len(nums1)
        l2=len(nums2)
        l=l1+l2
        arr=[]
        while i<l1 and j<l2:
            if nums1[i]<nums2[j]:
                arr+=[nums1[i]]
                i+=1
            else:
                arr+=[nums2[j]]
                j+=1
        if i>=l1:
            arr+=nums2[j:l2]
        elif j>=l2:
            arr+=nums1[i:l1]
        if l%2==0:
            med=(arr[l//2-1]+arr[l//2])/2.0
        else:
            med=arr[l//2]
        return med
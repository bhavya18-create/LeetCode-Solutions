class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[-1]*len(nums2)
        stack=[]
        for i in range(len(nums2)):
            while stack and nums2[i]>nums2[stack[-1]]:
                index=stack.pop()
                ans[index]=nums2[i]
            stack.append(i)
        res=[]    
        for i in nums1:
            p=nums2.index(i)
            res.append(ans[p])   
        return res     
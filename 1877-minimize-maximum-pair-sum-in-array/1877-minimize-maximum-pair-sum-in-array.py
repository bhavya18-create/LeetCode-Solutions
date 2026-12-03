class Solution:
    def minPairSum(self, nums: List[int]) -> int:
       nums.sort()
       n=len(nums)-1
       ans=0
       for i in range(len(nums)//2):
        p=nums[i]+nums[n-i]
        ans=max(p,ans)
       return ans 
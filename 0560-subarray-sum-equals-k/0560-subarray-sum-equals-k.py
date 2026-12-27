class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        p=[0]*len(nums)
        p[0]=nums[0]
        count=0
        for i in range(1,len(nums)):
            p[i]=p[i-1]+nums[i]     
        h={}
        h[0]=1
        for i in range(len(p)):
            count+=h.get(p[i]-k,0)
            h[p[i]]=1+h.get(p[i],0)
        return count            
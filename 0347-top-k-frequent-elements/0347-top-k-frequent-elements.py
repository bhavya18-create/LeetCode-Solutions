class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq={}
        p=[]
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1   
        p=sorted(freq,key=lambda x:freq[x],reverse=True)
        return p[:k]
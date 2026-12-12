import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        heap=[]
        dict={}
        p=[]
        for val in nums:
            if val not in dict:
                dict[val]=1
            else:
                dict[val]+=1
        for val,freq in dict.items():
            heapq.heappush(heap,[freq,val])
            if len(heap)>k:
                heapq.heappop(heap)
        for x in range(len(heap)):
            p.append(heap[x][1]) 
        return p                           
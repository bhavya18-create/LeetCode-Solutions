import heapq
class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap=[]
        p=[]
        for i in range(len(arr)):
            heapq.heappush(heap,[-abs(arr[i]-x),-arr[i]])
            if len(heap)>k:
                heapq.heappop(heap)
        for i in range(k):
            p.append(-heap[i][1])        
        return sorted(p)
import math
import heapq
class Solution:
    def kClosest(self,points:list[list[int]],k:int)->list[list[int]]:
        distances={}
        heap=[]
        p=[]
        for i in range(len(points)):
            key=(i,tuple(points[i]))
            distances[key]=math.dist(points[i],[0,0])
        for key,value in distances.items():
            heapq.heappush(heap,(value,key))
        for i in range(k):
            a=heapq.heappop(heap)[1]
            p.append(list(a[1]))
        return p
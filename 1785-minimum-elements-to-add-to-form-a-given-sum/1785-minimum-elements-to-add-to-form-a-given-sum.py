
class Solution:
    def minElements(self, nums: list[int], limit: int, goal: int) -> int:
        s=sum(nums)
        p=abs(goal-s)
        count=0
        if p==0:
            return 0
        count=(p+limit-1)//limit
        return count

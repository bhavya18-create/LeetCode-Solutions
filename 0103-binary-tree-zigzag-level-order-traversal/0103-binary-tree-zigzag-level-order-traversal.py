# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root :
            return []
        res=[]
        q=deque([root])
        ss=0
        while q:
            level=[]
            size=len(q)
            for i in range(size):
                n=q.popleft()
                level.append(n.val)
                if n.left:
                    q.append(n.left)    
                if n.right:
                    q.append(n.right)
            if ss%2==0:
                res.append(level)
            else:
                res.append(level[::-1])    
            ss+=1    
        return res    
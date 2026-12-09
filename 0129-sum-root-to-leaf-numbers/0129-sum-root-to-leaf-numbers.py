# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        res=""
        p=[]
        def dfs(root):
            nonlocal res
            if root==None :
                return
            res=res+str(root.val)
            dfs(root.left)
            dfs(root.right)
            if root.left==None and root.right==None:
                p.append(int(res))
            res=res[:-1]
        dfs(root) 
        return sum(p)       

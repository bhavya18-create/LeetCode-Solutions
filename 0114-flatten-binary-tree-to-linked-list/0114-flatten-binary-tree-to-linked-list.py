# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        def func(root):
            if root==None:
                return
            p=root.right
            root.right=root.left
            root.left=None
            func(root.right)    
            temp=root
            while temp.right:
                temp=temp.right
            temp.right=p
            func(p)
        func(root)        
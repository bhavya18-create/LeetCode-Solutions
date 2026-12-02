# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        p=[]
        def inorder(root):
            if root is None:
                return
            inorder(root.left)
            p.append(root.val)
            inorder(root.right)
        inorder(root)    
        for i in range(len(p)-1):
            if p[i]>=p[i+1]:
                return False
        return True        
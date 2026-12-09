# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        a=[]
        def inorder(node):
            if node is None:
                return 
            inorder(node.left)
            a.append(node.val)
            inorder(node.right)
        inorder(root)
        for i in range(len(a)-1):
            if a[i]>=a[i+1]:
                return False
                break
        return True
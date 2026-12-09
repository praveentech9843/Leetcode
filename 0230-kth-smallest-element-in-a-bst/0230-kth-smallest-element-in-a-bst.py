# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        a=[]
        def solve(node):
            if node is None:
                return 
            solve(node.left)
            a.append(node.val)
            solve(node.right)
        solve(root)
        return a[k-1]
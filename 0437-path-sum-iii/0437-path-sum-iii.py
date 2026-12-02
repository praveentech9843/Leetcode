# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        if root is None:
            return 0
        def dfs(root,curr):
            if root is None:
                return 0
            curr+=root.val
            count=0
            if curr==targetSum:
                count+=1
            count+=dfs(root.left,curr)
            count+=dfs(root.right,curr)
            return count    
        return (dfs(root,0)

        +self.pathSum(root.left,targetSum)
        +self.pathSum(root.right,targetSum)
        )
    
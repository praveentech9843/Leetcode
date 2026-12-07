# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root):

        if root is None:
            return []

        queue = [(root, 0, 0)]
        a = []

        for node, row, col in queue:

            a.append([col, row, node.val])

            if node.left:
                queue.append((node.left, row+1, col-1))

            if node.right:
                queue.append((node.right, row+1, col+1))

        a.sort()

        d = {}

        for col, row, val in a:

            if col not in d:
                d[col] = []

            d[col].append(val)

        return list(d.values())